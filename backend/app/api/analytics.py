from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks, Query
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List, Optional
from app.core.database import get_db
from app.models.analytics import VideoAnalytics, AnalyticsReport, ContentRecommendation
from app.models.tiktok import TikTokPost, TikTokAccount
from app.models.user import User
from app.schemas.analytics import VideoAnalytics as VideoAnalyticsSchema, VideoAnalyticsCreate, VideoAnalyticsUpdate, AnalyticsReport as AnalyticsReportSchema, AnalyticsReportCreate, AnalyticsReportUpdate, ContentRecommendation as ContentRecommendationSchema, ContentRecommendationCreate, ContentRecommendationUpdate
from app.api.auth import get_current_user
from app.utils.analytics_utils import AnalyticsUtils

router = APIRouter()
analytics_utils = AnalyticsUtils()

@router.post("/analytics", response_model=VideoAnalyticsSchema)
def create_analytics(analytics: VideoAnalyticsCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 检查发布是否存在
    post = db.query(TikTokPost).filter(TikTokPost.id == analytics.post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    # 检查发布是否属于当前用户
    account = db.query(TikTokAccount).filter(TikTokAccount.id == post.account_id).first()
    if account.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have access to this post"
        )
    
    # 计算互动率
    engagement_rate = analytics_utils.calculate_engagement_rate(
        analytics.view_count or 0,
        analytics.like_count or 0,
        analytics.comment_count or 0,
        analytics.share_count or 0
    )
    
    db_analytics = VideoAnalytics(
        post_id=analytics.post_id,
        view_count=analytics.view_count,
        like_count=analytics.like_count,
        comment_count=analytics.comment_count,
        share_count=analytics.share_count,
        complete_watch_rate=analytics.complete_watch_rate,
        follower_growth=analytics.follower_growth,
        engagement_rate=engagement_rate,
        metadata=analytics.metadata
    )
    db.add(db_analytics)
    db.commit()
    db.refresh(db_analytics)
    return db_analytics

@router.get("/analytics", response_model=List[VideoAnalyticsSchema])
def get_analytics(skip: int = 0, limit: int = 100, post_id: Optional[int] = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 获取当前用户的所有账号
    accounts = db.query(TikTokAccount).filter(TikTokAccount.user_id == current_user.id).all()
    account_ids = [account.id for account in accounts]
    
    # 获取这些账号的所有发布
    posts = db.query(TikTokPost).filter(TikTokPost.account_id.in_(account_ids)).all()
    post_ids = [post.id for post in posts]
    
    # 构建查询
    query = db.query(VideoAnalytics).filter(VideoAnalytics.post_id.in_(post_ids))
    
    # 如果指定了post_id，只获取该发布的分析数据
    if post_id:
        if post_id not in post_ids:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have access to this post"
            )
        query = query.filter(VideoAnalytics.post_id == post_id)
    
    analytics = query.offset(skip).limit(limit).all()
    return analytics

@router.get("/analytics/{analytics_id}", response_model=VideoAnalyticsSchema)
def get_analytics_by_id(analytics_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    analytics = db.query(VideoAnalytics).filter(VideoAnalytics.id == analytics_id).first()
    if not analytics:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Analytics not found"
        )
    
    # 检查发布是否属于当前用户
    post = db.query(TikTokPost).filter(TikTokPost.id == analytics.post_id).first()
    account = db.query(TikTokAccount).filter(TikTokAccount.id == post.account_id).first()
    if account.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have access to this analytics"
        )
    
    return analytics

@router.put("/analytics/{analytics_id}", response_model=VideoAnalyticsSchema)
def update_analytics(analytics_id: int, analytics_update: VideoAnalyticsUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    analytics = db.query(VideoAnalytics).filter(VideoAnalytics.id == analytics_id).first()
    if not analytics:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Analytics not found"
        )
    
    # 检查发布是否属于当前用户
    post = db.query(TikTokPost).filter(TikTokPost.id == analytics.post_id).first()
    account = db.query(TikTokAccount).filter(TikTokAccount.id == post.account_id).first()
    if account.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have access to this analytics"
        )
    
    # 计算互动率
    if any([analytics_update.view_count is not None, analytics_update.like_count is not None, analytics_update.comment_count is not None, analytics_update.share_count is not None]):
        view_count = analytics_update.view_count or analytics.view_count
        like_count = analytics_update.like_count or analytics.like_count
        comment_count = analytics_update.comment_count or analytics.comment_count
        share_count = analytics_update.share_count or analytics.share_count
        engagement_rate = analytics_utils.calculate_engagement_rate(view_count, like_count, comment_count, share_count)
        analytics_update.engagement_rate = engagement_rate
    
    update_data = analytics_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(analytics, field, value)
    db.commit()
    db.refresh(analytics)
    return analytics

@router.post("/reports", response_model=AnalyticsReportSchema)
def create_report(report: AnalyticsReportCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_report = AnalyticsReport(
        user_id=current_user.id,
        report_type=report.report_type,
        report_date=report.report_date,
        title=report.title,
        summary=report.summary,
        data=report.data,
        metadata=report.metadata
    )
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report

@router.get("/reports", response_model=List[AnalyticsReportSchema])
def get_reports(skip: int = 0, limit: int = 100, report_type: Optional[str] = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    query = db.query(AnalyticsReport).filter(AnalyticsReport.user_id == current_user.id)
    if report_type:
        query = query.filter(AnalyticsReport.report_type == report_type)
    reports = query.offset(skip).limit(limit).all()
    return reports

@router.get("/reports/{report_id}", response_model=AnalyticsReportSchema)
def get_report(report_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    report = db.query(AnalyticsReport).filter(AnalyticsReport.id == report_id, AnalyticsReport.user_id == current_user.id).first()
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found"
        )
    return report

@router.post("/reports/generate")
def generate_report(report_type: str, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 获取当前用户的所有账号
    accounts = db.query(TikTokAccount).filter(TikTokAccount.user_id == current_user.id).all()
    account_ids = [account.id for account in accounts]
    
    # 获取这些账号的所有发布
    posts = db.query(TikTokPost).filter(TikTokPost.account_id.in_(account_ids)).all()
    post_ids = [post.id for post in posts]
    
    # 获取这些发布的分析数据
    analytics = db.query(VideoAnalytics).filter(VideoAnalytics.post_id.in_(post_ids)).all()
    
    # 转换为字典列表
    analytics_data = [
        {
            "view_count": item.view_count,
            "like_count": item.like_count,
            "comment_count": item.comment_count,
            "share_count": item.share_count,
            "complete_watch_rate": item.complete_watch_rate,
            "follower_growth": item.follower_growth,
            "engagement_rate": item.engagement_rate
        }
        for item in analytics
    ]
    
    # 生成报告
    report_data = analytics_utils.generate_report(analytics_data, report_type)
    
    # 保存报告
    db_report = AnalyticsReport(
        user_id=current_user.id,
        report_type=report_type,
        report_date=datetime.utcnow(),
        title=report_data["title"],
        summary=report_data["summary"],
        data=report_data["data"]
    )
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    
    return db_report

@router.post("/recommendations", response_model=ContentRecommendationSchema)
def create_recommendation(recommendation: ContentRecommendationCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_recommendation = ContentRecommendation(
        user_id=current_user.id,
        recommendation_type=recommendation.recommendation_type,
        recommendation=recommendation.recommendation,
        confidence=recommendation.confidence,
        metadata=recommendation.metadata
    )
    db.add(db_recommendation)
    db.commit()
    db.refresh(db_recommendation)
    return db_recommendation

@router.get("/recommendations", response_model=List[ContentRecommendationSchema])
def get_recommendations(recommendation_type: Optional[str] = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    query = db.query(ContentRecommendation).filter(ContentRecommendation.user_id == current_user.id)
    if recommendation_type:
        query = query.filter(ContentRecommendation.recommendation_type == recommendation_type)
    recommendations = query.all()
    return recommendations

@router.post("/recommendations/generate")
def generate_recommendations(background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # 获取当前用户的所有账号
    accounts = db.query(TikTokAccount).filter(TikTokAccount.user_id == current_user.id).all()
    account_ids = [account.id for account in accounts]
    
    # 获取这些账号的所有发布
    posts = db.query(TikTokPost).filter(TikTokPost.account_id.in_(account_ids)).all()
    post_ids = [post.id for post in posts]
    
    # 获取这些发布的分析数据
    analytics = db.query(VideoAnalytics).filter(VideoAnalytics.post_id.in_(post_ids)).all()
    
    # 转换为字典列表
    analytics_data = [
        {
            "view_count": item.view_count,
            "like_count": item.like_count,
            "comment_count": item.comment_count,
            "share_count": item.share_count,
            "complete_watch_rate": item.complete_watch_rate,
            "follower_growth": item.follower_growth,
            "engagement_rate": item.engagement_rate
        }
        for item in analytics
    ]
    
    # 生成推荐
    recommendations_data = analytics_utils.generate_content_recommendations(analytics_data)
    
    # 保存推荐
    for rec in recommendations_data["recommendations"]:
        db_recommendation = ContentRecommendation(
            user_id=current_user.id,
            recommendation_type=rec["type"],
            recommendation={"value": rec["recommendation"]},
            confidence=rec["confidence"]
        )
        db.add(db_recommendation)
    
    db.commit()
    
    return recommendations_data
