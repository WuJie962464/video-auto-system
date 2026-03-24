from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.resource import Resource, ResourceSite
from app.models.user import User
from app.schemas.resource import Resource as ResourceSchema, ResourceCreate, ResourceUpdate, ResourceSite as ResourceSiteSchema, ResourceSiteCreate, ResourceSiteUpdate
from app.api.auth import get_current_user
from app.utils.crawler import Crawler
from app.utils.downloader import Downloader

router = APIRouter()
crawler = Crawler()
downloader = Downloader()

@router.get("/", response_model=List[ResourceSchema])
def get_resources(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    resources = db.query(Resource).offset(skip).limit(limit).all()
    return resources

@router.get("/{resource_id}", response_model=ResourceSchema)
def get_resource(resource_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    return resource

@router.post("/", response_model=ResourceSchema)
def create_resource(resource: ResourceCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_resource = Resource(
        title=resource.title,
        url=resource.url,
        type=resource.type,
        source=resource.source,
        status=resource.status,
        metadata=resource.metadata
    )
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return db_resource

@router.put("/{resource_id}", response_model=ResourceSchema)
def update_resource(resource_id: int, resource_update: ResourceUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    update_data = resource_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(resource, field, value)
    db.commit()
    db.refresh(resource)
    return resource

@router.delete("/{resource_id}")
def delete_resource(resource_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    db.delete(resource)
    db.commit()
    return {"message": "Resource deleted successfully"}

@router.post("/{resource_id}/download")
def download_resource(resource_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    
    def download_task():
        resource.status = "downloading"
        db.commit()
        
        # 确定文件类型
        if resource.url.startswith('http://') or resource.url.startswith('https://'):
            file_type = 'http'
        elif resource.url.startswith('magnet:'):
            file_type = 'magnet'
        elif resource.url.endswith('.torrent'):
            file_type = 'bt'
        else:
            resource.status = "failed"
            resource.metadata = {**(resource.metadata or {}), "error": "不支持的文件类型"}
            db.commit()
            return
        
        # 下载资源
        filepath, file_info = downloader.download(resource.url, file_type, resource.title)
        
        if filepath:
            resource.status = "downloaded"
            resource.file_path = filepath
            resource.file_size = file_info.get('file_size')
            resource.resolution = file_info.get('resolution')
            resource.duration = file_info.get('duration')
            resource.md5_hash = file_info.get('md5_hash')
        else:
            resource.status = "failed"
            resource.metadata = {**(resource.metadata or {}), "error": "下载失败"}
        
        db.commit()
    
    background_tasks.add_task(download_task)
    return {"message": "Download started in background"}

# Resource Site routes
@router.get("/sites/list", response_model=List[ResourceSiteSchema])
def get_resource_sites(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    sites = db.query(ResourceSite).all()
    return sites

@router.post("/sites", response_model=ResourceSiteSchema)
def create_resource_site(site: ResourceSiteCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_site = ResourceSite(
        name=site.name,
        url=site.url,
        type=site.type,
        crawl_rules=site.crawl_rules,
        is_active=site.is_active
    )
    db.add(db_site)
    db.commit()
    db.refresh(db_site)
    return db_site

@router.put("/sites/{site_id}", response_model=ResourceSiteSchema)
def update_resource_site(site_id: int, site_update: ResourceSiteUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    site = db.query(ResourceSite).filter(ResourceSite.id == site_id).first()
    if not site:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource site not found"
        )
    update_data = site_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(site, field, value)
    db.commit()
    db.refresh(site)
    return site

@router.delete("/sites/{site_id}")
def delete_resource_site(site_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    site = db.query(ResourceSite).filter(ResourceSite.id == site_id).first()
    if not site:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource site not found"
        )
    db.delete(site)
    db.commit()
    return {"message": "Resource site deleted successfully"}

@router.post("/sites/{site_id}/crawl")
def crawl_resource_site(site_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    site = db.query(ResourceSite).filter(ResourceSite.id == site_id).first()
    if not site:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource site not found"
        )
    
    def crawl_task():
        # 爬取站点资源
        resources = crawler.crawl(site.type, site.url, site.crawl_rules)
        
        # 保存爬取到的资源
        for resource_data in resources:
            # 检查是否已存在
            existing_resource = db.query(Resource).filter(Resource.url == resource_data.get('url')).first()
            if not existing_resource:
                new_resource = Resource(
                    title=resource_data.get('title'),
                    url=resource_data.get('url'),
                    type='movie',  # 默认类型，实际应用中可能需要根据内容判断
                    source=site.name,
                    status='pending',
                    metadata=resource_data
                )
                db.add(new_resource)
        
        db.commit()
    
    background_tasks.add_task(crawl_task)
    return {"message": "Crawling started in background"}
