import os
import requests
import json
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
import pandas as pd
import matplotlib.pyplot as plt
import io
import base64

class AnalyticsUtils:
    def __init__(self, api_base_url: str = "https://open.douyin.com"):
        self.api_base_url = api_base_url
    
    def get_video_data(self, access_token: str, video_id: str) -> Dict[str, Any]:
        """获取视频数据"""
        video_data_url = f"{self.api_base_url}/video/data/"
        params = {
            "access_token": access_token,
            "video_id": video_id
        }
        try:
            response = requests.get(video_data_url, params=params)
            return response.json()
        except Exception as e:
            print(f"获取视频数据失败: {e}")
            return {
                "error": str(e)
            }
    
    def calculate_engagement_rate(self, view_count: int, like_count: int, comment_count: int, share_count: int) -> float:
        """计算互动率"""
        if view_count == 0:
            return 0.0
        return (like_count + comment_count + share_count) / view_count * 100
    
    def generate_report(self, analytics_data: List[Dict[str, Any]], report_type: str) -> Dict[str, Any]:
        """生成运营报告"""
        if not analytics_data:
            return {
                "title": f"{report_type} Report",
                "summary": "No data available",
                "data": {}
            }
        
        # 计算总播放量、总点赞量等
        total_views = sum(item.get("view_count", 0) for item in analytics_data)
        total_likes = sum(item.get("like_count", 0) for item in analytics_data)
        total_comments = sum(item.get("comment_count", 0) for item in analytics_data)
        total_shares = sum(item.get("share_count", 0) for item in analytics_data)
        total_followers = sum(item.get("follower_growth", 0) for item in analytics_data)
        
        # 计算平均完播率和互动率
        avg_complete_watch_rate = sum(item.get("complete_watch_rate", 0) for item in analytics_data) / len(analytics_data)
        avg_engagement_rate = sum(item.get("engagement_rate", 0) for item in analytics_data) / len(analytics_data)
        
        # 找出表现最好的视频
        best_video = max(analytics_data, key=lambda x: x.get("view_count", 0))
        
        # 生成报告
        report = {
            "title": f"{report_type.capitalize()} Report",
            "summary": f"Total views: {total_views}, Total likes: {total_likes}, Total comments: {total_comments}, Total shares: {total_shares}, Total followers: {total_followers}",
            "data": {
                "total_views": total_views,
                "total_likes": total_likes,
                "total_comments": total_comments,
                "total_shares": total_shares,
                "total_followers": total_followers,
                "avg_complete_watch_rate": avg_complete_watch_rate,
                "avg_engagement_rate": avg_engagement_rate,
                "best_video": best_video
            }
        }
        
        return report
    
    def generate_chart(self, data: List[Dict[str, Any]], x_key: str, y_key: str, chart_type: str = "bar") -> str:
        """生成图表"""
        try:
            # 创建DataFrame
            df = pd.DataFrame(data)
            
            # 创建图表
            plt.figure(figsize=(10, 6))
            
            if chart_type == "bar":
                plt.bar(df[x_key], df[y_key])
            elif chart_type == "line":
                plt.plot(df[x_key], df[y_key])
            elif chart_type == "scatter":
                plt.scatter(df[x_key], df[y_key])
            
            # 设置标题和标签
            plt.title(f"{y_key} vs {x_key}")
            plt.xlabel(x_key)
            plt.ylabel(y_key)
            
            # 保存图表为base64
            buffer = io.BytesIO()
            plt.savefig(buffer, format="png")
            buffer.seek(0)
            image_base64 = base64.b64encode(buffer.read()).decode("utf-8")
            plt.close()
            
            return image_base64
        except Exception as e:
            print(f"生成图表失败: {e}")
            return ""
    
    def analyze_content_performance(self, analytics_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """分析内容表现"""
        if not analytics_data:
            return {
                "insights": "No data available"
            }
        
        # 分析数据
        df = pd.DataFrame(analytics_data)
        
        # 计算各指标的平均值和标准差
        stats = df.describe()
        
        # 找出表现最好的内容类型
        # 这里简化处理，实际应用中可能需要根据内容标签进行分析
        
        # 生成洞察
        insights = {
            "average_views": stats.loc["mean", "view_count"] if "view_count" in stats.columns else 0,
            "average_likes": stats.loc["mean", "like_count"] if "like_count" in stats.columns else 0,
            "average_comments": stats.loc["mean", "comment_count"] if "comment_count" in stats.columns else 0,
            "average_shares": stats.loc["mean", "share_count"] if "share_count" in stats.columns else 0,
            "average_complete_watch_rate": stats.loc["mean", "complete_watch_rate"] if "complete_watch_rate" in stats.columns else 0,
            "average_engagement_rate": stats.loc["mean", "engagement_rate"] if "engagement_rate" in stats.columns else 0,
            "insights": "Analysis completed"
        }
        
        return insights
    
    def generate_content_recommendations(self, analytics_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """生成内容推荐"""
        if not analytics_data:
            return {
                "recommendations": []
            }
        
        # 分析数据
        df = pd.DataFrame(analytics_data)
        
        # 这里使用简单的方法，实际应用中可能需要使用更复杂的算法
        # 例如，基于播放量、互动率等指标推荐内容类型、时长、发布时间等
        
        # 生成推荐
        recommendations = [
            {
                "type": "topic",
                "recommendation": "热门影视解说",
                "confidence": 0.85
            },
            {
                "type": "duration",
                "recommendation": "1-2分钟",
                "confidence": 0.90
            },
            {
                "type": "time",
                "recommendation": "18:00-20:00",
                "confidence": 0.80
            }
        ]
        
        return {
            "recommendations": recommendations
        }
    
    def export_report(self, report: Dict[str, Any], format: str = "json") -> str:
        """导出报告"""
        if format == "json":
            return json.dumps(report, indent=2, ensure_ascii=False)
        elif format == "csv":
            # 转换为CSV格式
            data = report.get("data", {})
            df = pd.DataFrame([data])
            return df.to_csv(index=False, encoding="utf-8-sig")
        else:
            return "Unsupported format"
