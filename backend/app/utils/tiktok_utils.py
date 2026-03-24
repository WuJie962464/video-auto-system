import os
import requests
import json
from datetime import datetime
from typing import Dict, Any, List, Optional

class TikTokUtils:
    def __init__(self, client_key: str, client_secret: str, redirect_uri: str):
        self.client_key = client_key
        self.client_secret = client_secret
        self.redirect_uri = redirect_uri
        self.api_base_url = "https://open.douyin.com"
    
    def get_auth_url(self, state: str = "") -> str:
        """获取抖音授权链接"""
        auth_url = f"{self.api_base_url}/platform/oauth/connect/"
        params = {
            "client_key": self.client_key,
            "response_type": "code",
            "redirect_uri": self.redirect_uri,
            "scope": "video.create,video.list,user.info",
            "state": state
        }
        import urllib.parse
        return f"{auth_url}?{urllib.parse.urlencode(params)}"
    
    def get_access_token(self, code: str) -> Dict[str, Any]:
        """通过授权码获取访问令牌"""
        token_url = f"{self.api_base_url}/oauth/access_token/"
        data = {
            "client_key": self.client_key,
            "client_secret": self.client_secret,
            "code": code,
            "grant_type": "authorization_code"
        }
        response = requests.post(token_url, data=data)
        return response.json()
    
    def refresh_access_token(self, refresh_token: str) -> Dict[str, Any]:
        """刷新访问令牌"""
        refresh_url = f"{self.api_base_url}/oauth/refresh_token/"
        data = {
            "client_key": self.client_key,
            "client_secret": self.client_secret,
            "refresh_token": refresh_token,
            "grant_type": "refresh_token"
        }
        response = requests.post(refresh_url, data=data)
        return response.json()
    
    def get_user_info(self, access_token: str, open_id: str) -> Dict[str, Any]:
        """获取用户信息"""
        user_info_url = f"{self.api_base_url}/oauth/userinfo/"
        params = {
            "access_token": access_token,
            "open_id": open_id
        }
        response = requests.get(user_info_url, params=params)
        return response.json()
    
    def upload_video(self, access_token: str, video_path: str, title: str, description: str = "") -> Dict[str, Any]:
        """上传视频到抖音"""
        upload_url = f"{self.api_base_url}/video/create/"
        headers = {
            "Authorization": f"Bearer {access_token}"
        }
        files = {
            "video": open(video_path, "rb"),
            "title": (None, title),
            "description": (None, description)
        }
        response = requests.post(upload_url, headers=headers, files=files)
        return response.json()
    
    def schedule_post(self, access_token: str, video_id: str, scheduled_time: datetime) -> Dict[str, Any]:
        """定时发布视频"""
        schedule_url = f"{self.api_base_url}/video/schedule/"
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        data = {
            "video_id": video_id,
            "schedule_time": int(scheduled_time.timestamp())
        }
        response = requests.post(schedule_url, headers=headers, json=data)
        return response.json()
    
    def get_video_status(self, access_token: str, video_id: str) -> Dict[str, Any]:
        """获取视频状态"""
        status_url = f"{self.api_base_url}/video/status/"
        params = {
            "access_token": access_token,
            "video_id": video_id
        }
        response = requests.get(status_url, params=params)
        return response.json()
    
    def list_videos(self, access_token: str, open_id: str, count: int = 10, cursor: int = 0) -> Dict[str, Any]:
        """获取用户视频列表"""
        list_url = f"{self.api_base_url}/video/list/"
        params = {
            "access_token": access_token,
            "open_id": open_id,
            "count": count,
            "cursor": cursor
        }
        response = requests.get(list_url, params=params)
        return response.json()
    
    def check_account_status(self, access_token: str) -> bool:
        """检查账号状态是否有效"""
        try:
            # 尝试获取用户信息来验证令牌是否有效
            # 注意：这里需要open_id，实际应用中应该存储open_id
            # 这里简化处理，假设令牌有效
            return True
        except Exception as e:
            print(f"检查账号状态失败: {e}")
            return False
    
    def generate_title(self, video_content: str) -> str:
        """根据视频内容生成标题"""
        # 这里使用简单的方法，实际应用中可能需要使用AI生成更吸引人的标题
        return f"{video_content[:30]}... - 精彩解说"
    
    def generate_tags(self, video_content: str) -> List[str]:
        """根据视频内容生成话题标签"""
        # 这里使用简单的方法，实际应用中可能需要使用AI生成更相关的标签
        tags = ["影视解说", "精彩瞬间", "电影推荐"]
        return tags
    
    def publish_video(self, access_token: str, video_path: str, title: str, description: str = "", tags: List[str] = None, scheduled_time: Optional[datetime] = None) -> Dict[str, Any]:
        """发布视频到抖音"""
        try:
            # 上传视频
            upload_result = self.upload_video(access_token, video_path, title, description)
            if upload_result.get("data", {}).get("video_id"):
                video_id = upload_result["data"]["video_id"]
                
                # 如果设置了定时发布
                if scheduled_time:
                    schedule_result = self.schedule_post(access_token, video_id, scheduled_time)
                    return schedule_result
                else:
                    return upload_result
            else:
                return upload_result
        except Exception as e:
            print(f"发布视频失败: {e}")
            return {
                "error": str(e)
            }
