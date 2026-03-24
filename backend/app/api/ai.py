from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.ai import AIScript, AIDubbing, Subtitle
from app.models.video import Video
from app.models.user import User
from app.schemas.ai import AIScript as AIScriptSchema, AIScriptCreate, AIScriptUpdate, AIDubbing as AIDubbingSchema, AIDubbingCreate, AIDubbingUpdate, Subtitle as SubtitleSchema, SubtitleCreate, SubtitleUpdate
from app.api.auth import get_current_user
from app.utils.ai_utils import AIUtils
from app.core.config import settings

router = APIRouter()
ai_utils = AIUtils(settings.OPENAI_API_KEY)

@router.get("/scripts", response_model=List[AIScriptSchema])
def get_scripts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    scripts = db.query(AIScript).offset(skip).limit(limit).all()
    return scripts

@router.get("/scripts/{script_id}", response_model=AIScriptSchema)
def get_script(script_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    script = db.query(AIScript).filter(AIScript.id == script_id).first()
    if not script:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Script not found"
        )
    return script

@router.post("/scripts", response_model=AIScriptSchema)
def create_script(script: AIScriptCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 检查视频是否存在
    video = db.query(Video).filter(Video.id == script.video_id).first()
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
    
    db_script = AIScript(
        video_id=script.video_id,
        style=script.style,
        content="",
        status="pending",
        metadata=script.metadata
    )
    db.add(db_script)
    db.commit()
    db.refresh(db_script)
    return db_script

@router.put("/scripts/{script_id}", response_model=AIScriptSchema)
def update_script(script_id: int, script_update: AIScriptUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    script = db.query(AIScript).filter(AIScript.id == script_id).first()
    if not script:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Script not found"
        )
    update_data = script_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(script, field, value)
    db.commit()
    db.refresh(script)
    return script

@router.post("/scripts/{script_id}/generate")
def generate_script(script_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    script = db.query(AIScript).filter(AIScript.id == script_id).first()
    if not script:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Script not found"
        )
    
    def generate_task():
        script.status = "generating"
        db.commit()
        
        # 获取视频信息
        video = db.query(Video).filter(Video.id == script.video_id).first()
        if not video or not video.output_path:
            script.status = "failed"
            script.metadata = {**(script.metadata or {}), "error": "视频文件不存在"}
            db.commit()
            return
        
        # 生成文案
        generated_script = ai_utils.generate_script(video.output_path, script.style)
        
        if generated_script:
            script.status = "generated"
            script.content = generated_script
        else:
            script.status = "failed"
            script.metadata = {**(script.metadata or {}), "error": "生成文案失败"}
        
        db.commit()
    
    background_tasks.add_task(generate_task)
    return {"message": "Script generation started in background"}

@router.get("/dubbings", response_model=List[AIDubbingSchema])
def get_dubbings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    dubbings = db.query(AIDubbing).offset(skip).limit(limit).all()
    return dubbings

@router.post("/dubbings", response_model=AIDubbingSchema)
def create_dubbing(dubbing: AIDubbingCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 检查脚本是否存在
    script = db.query(AIScript).filter(AIScript.id == dubbing.script_id).first()
    if not script:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Script not found"
        )
    
    # 检查脚本是否已生成
    if script.status != "generated":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Script not generated yet"
        )
    
    db_dubbing = AIDubbing(
        script_id=dubbing.script_id,
        voice_type=dubbing.voice_type,
        speed=dubbing.speed,
        pitch=dubbing.pitch,
        status="pending",
        metadata=dubbing.metadata
    )
    db.add(db_dubbing)
    db.commit()
    db.refresh(db_dubbing)
    return db_dubbing

@router.post("/dubbings/{dubbing_id}/generate")
def generate_dubbing(dubbing_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    dubbing = db.query(AIDubbing).filter(AIDubbing.id == dubbing_id).first()
    if not dubbing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dubbing not found"
        )
    
    def generate_task():
        dubbing.status = "generating"
        db.commit()
        
        # 获取脚本信息
        script = db.query(AIScript).filter(AIScript.id == dubbing.script_id).first()
        if not script or not script.content:
            dubbing.status = "failed"
            dubbing.metadata = {**(dubbing.metadata or {}), "error": "脚本内容不存在"}
            db.commit()
            return
        
        # 生成配音
        audio_path = ai_utils.generate_dubbing(script.content, dubbing.voice_type, dubbing.speed, dubbing.pitch)
        
        if audio_path:
            dubbing.status = "generated"
            dubbing.audio_path = audio_path
            
            # 生成字幕
            subtitles = ai_utils.generate_subtitles(audio_path)
            for subtitle in subtitles:
                db_subtitle = Subtitle(
                    dubbing_id=dubbing.id,
                    content=subtitle['content'],
                    start_time=subtitle['start_time'],
                    end_time=subtitle['end_time'],
                    language="zh"
                )
                db.add(db_subtitle)
        else:
            dubbing.status = "failed"
            dubbing.metadata = {**(dubbing.metadata or {}), "error": "生成配音失败"}
        
        db.commit()
    
    background_tasks.add_task(generate_task)
    return {"message": "Dubbing generation started in background"}

@router.get("/subtitles", response_model=List[SubtitleSchema])
def get_subtitles(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    subtitles = db.query(Subtitle).offset(skip).limit(limit).all()
    return subtitles

@router.get("/dubbings/{dubbing_id}/subtitles", response_model=List[SubtitleSchema])
def get_dubbing_subtitles(dubbing_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    subtitles = db.query(Subtitle).filter(Subtitle.dubbing_id == dubbing_id).all()
    return subtitles
