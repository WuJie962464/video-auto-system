from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks, Query
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List, Optional
from app.core.database import get_db
from app.models.tiktok import TikTokAccount, TikTokPost
from app.models.compilation import Compilation
from app.models.user import User
from app.schemas.tiktok import TikTokAccount as TikTokAccountSchema, TikTokAccountCreate, TikTokAccountUpdate, TikTokPost as TikTokPostSchema, TikTokPostCreate, TikTokPostUpdate
from app.api.auth import get_current_user
from app.utils.tiktok_utils import TikTokUtils
from app.core.config import settings

router = APIRouter()
tiktok_utils = TikTokUtils(
    client_key=settings.TIKTOK_CLIENT_KEY,
    client_secret=settings.TIKTOK_CLIENT_SECRET,
    redirect_uri=settings.TIKTOK_REDIRECT_URI
)

@router.get("/auth-url")
def get_auth_url(state: str = ""):
    auth_url = tiktok_utils.get_auth_url(state)
    return {"auth_url": auth_url}

@router.post("/accounts", response_model=TikTokAccountSchema)
def create_account(code: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 获取访问令牌
    token_result = tiktok_utils.get_access_token(code)
    if "data" not in token_result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to get access token: {token_result.get('message', 'Unknown error')}"
        )
    
    data = token_result["data"]
    
    # 获取用户信息
    user_info = tiktok_utils.get_user_info(data["access_token"], data["open_id"])
    if "data" not in user_info:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to get user info: {user_info.get('message', 'Unknown error')}"
        )
    
    user_data = user_info["data"]
    
    # 创建账号
    db_account = TikTokAccount(
        user_id=current_user.id,
        nickname=user_data.get("nickname"),
        username=user_data.get("username"),
        avatar_url=user_data.get("avatar_url"),
        access_token=data["access_token"],
        refresh_token=data["refresh_token"],
        expires_at=data["expires_at"],
        status="active",
        metadata=user_data
    )
    db.add(db_account)
    db.commit()
    db.refresh(db_account)
    return db_account

@router.get("/accounts", response_model=List[TikTokAccountSchema])
def get_accounts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    accounts = db.query(TikTokAccount).filter(TikTokAccount.user_id == current_user.id).offset(skip).limit(limit).all()
    return accounts

@router.get("/accounts/{account_id}", response_model=TikTokAccountSchema)
def get_account(account_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    account = db.query(TikTokAccount).filter(TikTokAccount.id == account_id, TikTokAccount.user_id == current_user.id).first()
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found"
        )
    return account

@router.put("/accounts/{account_id}", response_model=TikTokAccountSchema)
def update_account(account_id: int, account_update: TikTokAccountUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    account = db.query(TikTokAccount).filter(TikTokAccount.id == account_id, TikTokAccount.user_id == current_user.id).first()
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found"
        )
    update_data = account_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(account, field, value)
    db.commit()
    db.refresh(account)
    return account

@router.delete("/accounts/{account_id}")
def delete_account(account_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    account = db.query(TikTokAccount).filter(TikTokAccount.id == account_id, TikTokAccount.user_id == current_user.id).first()
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found"
        )
    db.delete(account)
    db.commit()
    return {"message": "Account deleted"}

@router.post("/posts", response_model=TikTokPostSchema)
def create_post(post: TikTokPostCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 检查账号是否存在且属于当前用户
    account = db.query(TikTokAccount).filter(TikTokAccount.id == post.account_id, TikTokAccount.user_id == current_user.id).first()
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found"
        )
    
    # 检查账号状态
    if account.status != "active":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Account is not active"
        )
    
    # 检查编译是否存在
    compilation = db.query(Compilation).filter(Compilation.id == post.compilation_id).first()
    if not compilation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Compilation not found"
        )
    
    # 检查编译是否已完成
    if compilation.status != "completed":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Compilation not completed yet"
        )
    
    db_post = TikTokPost(
        account_id=post.account_id,
        compilation_id=post.compilation_id,
        title=post.title,
        description=post.description,
        tags=post.tags,
        scheduled_at=post.scheduled_at,
        status="pending",
        metadata=post.metadata
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

@router.get("/posts", response_model=List[TikTokPostSchema])
def get_posts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 获取当前用户的所有账号
    accounts = db.query(TikTokAccount).filter(TikTokAccount.user_id == current_user.id).all()
    account_ids = [account.id for account in accounts]
    
    # 获取这些账号的所有发布
    posts = db.query(TikTokPost).filter(TikTokPost.account_id.in_(account_ids)).offset(skip).limit(limit).all()
    return posts

@router.get("/posts/{post_id}", response_model=TikTokPostSchema)
def get_post(post_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 获取当前用户的所有账号
    accounts = db.query(TikTokAccount).filter(TikTokAccount.user_id == current_user.id).all()
    account_ids = [account.id for account in accounts]
    
    # 获取发布
    post = db.query(TikTokPost).filter(TikTokPost.id == post_id, TikTokPost.account_id.in_(account_ids)).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    return post

@router.put("/posts/{post_id}", response_model=TikTokPostSchema)
def update_post(post_id: int, post_update: TikTokPostUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 获取当前用户的所有账号
    accounts = db.query(TikTokAccount).filter(TikTokAccount.user_id == current_user.id).all()
    account_ids = [account.id for account in accounts]
    
    # 获取发布
    post = db.query(TikTokPost).filter(TikTokPost.id == post_id, TikTokPost.account_id.in_(account_ids)).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    update_data = post_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(post, field, value)
    db.commit()
    db.refresh(post)
    return post

@router.post("/posts/{post_id}/publish")
def publish_post(post_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 获取当前用户的所有账号
    accounts = db.query(TikTokAccount).filter(TikTokAccount.user_id == current_user.id).all()
    account_ids = [account.id for account in accounts]
    
    # 获取发布
    post = db.query(TikTokPost).filter(TikTokPost.id == post_id, TikTokPost.account_id.in_(account_ids)).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    # 检查发布状态
    if post.status == "completed":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Post already published"
        )
    
    def publish_task():
        post.status = "processing"
        db.commit()
        
        # 获取账号信息
        account = db.query(TikTokAccount).filter(TikTokAccount.id == post.account_id).first()
        if not account:
            post.status = "failed"
            post.metadata = {**(post.metadata or {}), "error": "账号不存在"}
            db.commit()
            return
        
        # 获取编译信息
        compilation = db.query(Compilation).filter(Compilation.id == post.compilation_id).first()
        if not compilation:
            post.status = "failed"
            post.metadata = {**(post.metadata or {}), "error": "编译不存在"}
            db.commit()
            return
        
        # 发布视频
        result = tiktok_utils.publish_video(
            access_token=account.access_token,
            video_path=compilation.output_path,
            title=post.title,
            description=post.description or "",
            tags=post.tags,
            scheduled_time=post.scheduled_at
        )
        
        if "data" in result and "video_id" in result["data"]:
            post.status = "completed"
            post.video_id = result["data"]["video_id"]
            post.video_url = f"https://www.douyin.com/video/{result['data']['video_id']}"
            post.published_at = post.scheduled_at or datetime.utcnow()
            post.metadata = {**(post.metadata or {}), "publish_result": result}
        else:
            post.status = "failed"
            post.metadata = {**(post.metadata or {}), "error": "发布失败", "publish_result": result}
        
        db.commit()
    
    background_tasks.add_task(publish_task)
    return {"message": "Video publishing started in background"}
