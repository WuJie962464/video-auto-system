from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.compilation import Compilation, ComplianceCheck
from app.models.video import Video
from app.models.ai import AIScript, AIDubbing, Subtitle
from app.models.user import User
from app.schemas.compilation import Compilation as CompilationSchema, CompilationCreate, CompilationUpdate, ComplianceCheck as ComplianceCheckSchema, ComplianceCheckCreate, ComplianceCheckUpdate
from app.api.auth import get_current_user
from app.utils.compilation import CompilationUtils

router = APIRouter()
compilation_utils = CompilationUtils()

@router.get("/", response_model=List[CompilationSchema])
def get_compilations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    compilations = db.query(Compilation).offset(skip).limit(limit).all()
    return compilations

@router.get("/{compilation_id}", response_model=CompilationSchema)
def get_compilation(compilation_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    compilation = db.query(Compilation).filter(Compilation.id == compilation_id).first()
    if not compilation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compilation not found"
        )
    return compilation

@router.post("/", response_model=CompilationSchema)
def create_compilation(compilation: CompilationCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 检查视频是否存在
    video = db.query(Video).filter(Video.id == compilation.video_id).first()
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Video not found"
        )
    
    # 检查视频是否已处理完成
    if video.status != "completed":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Video not processed yet"
        )
    
    # 检查配音是否存在
    dubbing = db.query(AIDubbing).filter(AIDubbing.id == compilation.dubbing_id).first()
    if not dubbing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dubbing not found"
        )
    
    # 检查配音是否已生成
    if dubbing.status != "generated":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Dubbing not generated yet"
        )
    
    db_compilation = Compilation(
        video_id=compilation.video_id,
        dubbing_id=compilation.dubbing_id,
        title=compilation.title,
        input_video_path=video.output_path,
        input_audio_path=dubbing.audio_path,
        status="pending",
        metadata=compilation.metadata
    )
    db.add(db_compilation)
    db.commit()
    db.refresh(db_compilation)
    return db_compilation

@router.put("/{compilation_id}", response_model=CompilationSchema)
def update_compilation(compilation_id: int, compilation_update: CompilationUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    compilation = db.query(Compilation).filter(Compilation.id == compilation_id).first()
    if not compilation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compilation not found"
        )
    update_data = compilation_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(compilation, field, value)
    db.commit()
    db.refresh(compilation)
    return compilation

@router.post("/{compilation_id}/compile")
def compile_video(compilation_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    compilation = db.query(Compilation).filter(Compilation.id == compilation_id).first()
    if not compilation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compilation not found"
        )
    
    def compile_task():
        compilation.status = "processing"
        db.commit()
        
        # 获取字幕
        dubbing = db.query(AIDubbing).filter(AIDubbing.id == compilation.dubbing_id).first()
        if not dubbing:
            compilation.status = "failed"
            compilation.metadata = {**(compilation.metadata or {}), "error": "配音不存在"}
            db.commit()
            return
        
        subtitles = db.query(Subtitle).filter(Subtitle.dubbing_id == dubbing.id).all()
        subtitle_list = [
            {
                "content": subtitle.content,
                "start_time": subtitle.start_time,
                "end_time": subtitle.end_time
            }
            for subtitle in subtitles
        ]
        
        # 编译视频
        output_path = compilation_utils.compile_video(
            compilation.input_video_path,
            compilation.input_audio_path,
            subtitle_list
        )
        
        if output_path:
            compilation.status = "completed"
            compilation.output_path = output_path
            # 这里可以添加视频信息的提取
        else:
            compilation.status = "failed"
            compilation.metadata = {**(compilation.metadata or {}), "error": "编译视频失败"}
        
        db.commit()
    
    background_tasks.add_task(compile_task)
    return {"message": "Video compilation started in background"}

@router.get("/{compilation_id}/compliance-checks", response_model=List[ComplianceCheckSchema])
def get_compliance_checks(compilation_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    checks = db.query(ComplianceCheck).filter(ComplianceCheck.compilation_id == compilation_id).all()
    return checks

@router.post("/{compilation_id}/compliance-checks")
def run_compliance_checks(compilation_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    compilation = db.query(Compilation).filter(Compilation.id == compilation_id).first()
    if not compilation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compilation not found"
        )
    
    # 检查视频是否已编译完成
    if compilation.status != "completed":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Compilation not completed yet"
        )
    
    def check_task():
        # 获取脚本内容
        dubbing = db.query(AIDubbing).filter(AIDubbing.id == compilation.dubbing_id).first()
        script = db.query(AIScript).filter(AIScript.id == dubbing.script_id).first()
        script_content = script.content if script else ""
        
        # 运行合规检查
        check_results = compilation_utils.run_compliance_checks(compilation.output_path, script_content)
        
        # 保存检查结果
        for check_type, result in check_results.get('checks', {}).items():
            db_check = ComplianceCheck(
                compilation_id=compilation.id,
                check_type=check_type,
                status=result['status'],
                result=result,
                metadata={}
            )
            db.add(db_check)
        
        db.commit()
    
    background_tasks.add_task(check_task)
    return {"message": "Compliance checks started in background"}
