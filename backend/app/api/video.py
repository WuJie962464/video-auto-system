from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.video import Video, ClipSegment
from app.models.resource import Resource
from app.models.user import User
from app.schemas.video import Video as VideoSchema, VideoCreate, VideoUpdate, VideoWithSegments, ClipSegment as ClipSegmentSchema, ClipSegmentCreate
from app.api.auth import get_current_user
from app.utils.video_editor import VideoEditor

router = APIRouter()
video_editor = VideoEditor()

@router.get("/", response_model=List[VideoSchema])
def get_videos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    videos = db.query(Video).offset(skip).limit(limit).all()
    return videos

@router.get("/{video_id}", response_model=VideoWithSegments)
def get_video(video_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Video not found"
        )
    # 获取视频的片段
    segments = db.query(ClipSegment).filter(ClipSegment.video_id == video_id).all()
    video_dict = video.__dict__
    video_dict['segments'] = segments
    return video_dict

@router.post("/", response_model=VideoSchema)
def create_video(video: VideoCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 检查资源是否存在
    resource = db.query(Resource).filter(Resource.id == video.resource_id).first()
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    
    # 检查资源是否已下载
    if resource.status != "downloaded":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Resource not downloaded yet"
        )
    
    db_video = Video(
        resource_id=video.resource_id,
        title=video.title,
        input_path=resource.file_path,
        clip_rules=video.clip_rules,
        metadata=video.metadata
    )
    db.add(db_video)
    db.commit()
    db.refresh(db_video)
    return db_video

@router.put("/{video_id}", response_model=VideoSchema)
def update_video(video_id: int, video_update: VideoUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Video not found"
        )
    update_data = video_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(video, field, value)
    db.commit()
    db.refresh(video)
    return video

@router.delete("/{video_id}")
def delete_video(video_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Video not found"
        )
    # 删除相关的片段
    segments = db.query(ClipSegment).filter(ClipSegment.video_id == video_id).all()
    for segment in segments:
        db.delete(segment)
    # 删除视频
    db.delete(video)
    db.commit()
    return {"message": "Video deleted successfully"}

@router.post("/{video_id}/process")
def process_video(video_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Video not found"
        )
    
    def process_task():
        video.status = "processing"
        db.commit()
        
        # 处理视频
        output_path, segments = video_editor.process_video(video.input_path, video.clip_rules)
        
        if output_path:
            video.status = "completed"
            video.output_path = output_path
            
            # 保存片段信息
            for segment in segments:
                db_segment = ClipSegment(
                    video_id=video.id,
                    start_time=segment['start_time'],
                    end_time=segment['end_time'],
                    type=segment['type'],
                    score=segment['score'],
                    metadata=segment.get('metadata', {})
                )
                db.add(db_segment)
        else:
            video.status = "failed"
            video.metadata = {**(video.metadata or {}), "error": "处理视频失败"}
        
        db.commit()
    
    background_tasks.add_task(process_task)
    return {"message": "Video processing started in background"}

@router.get("/{video_id}/segments", response_model=List[ClipSegmentSchema])
def get_video_segments(video_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    segments = db.query(ClipSegment).filter(ClipSegment.video_id == video_id).all()
    return segments

@router.post("/segments", response_model=ClipSegmentSchema)
def create_segment(segment: ClipSegmentCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 检查视频是否存在
    video = db.query(Video).filter(Video.id == segment.video_id).first()
    if not video:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Video not found"
        )
    
    db_segment = ClipSegment(
        video_id=segment.video_id,
        start_time=segment.start_time,
        end_time=segment.end_time,
        type=segment.type,
        score=segment.score,
        metadata=segment.metadata
    )
    db.add(db_segment)
    db.commit()
    db.refresh(db_segment)
    return db_segment
