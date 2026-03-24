import requests
import os
import hashlib
import subprocess
from typing import Optional
from tqdm import tqdm

class Downloader:
    def __init__(self, download_dir: str = './downloads'):
        self.download_dir = download_dir
        os.makedirs(self.download_dir, exist_ok=True)
    
    def download_http(self, url: str, filename: Optional[str] = None) -> str:
        """下载HTTP/HTTPS资源"""
        try:
            if not filename:
                filename = url.split('/')[-1]
            filepath = os.path.join(self.download_dir, filename)
            
            response = requests.get(url, stream=True, timeout=300)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            
            with open(filepath, 'wb') as f, tqdm(
                desc=filename,
                total=total_size,
                unit='iB',
                unit_scale=True,
                unit_divisor=1024,
            ) as bar:
                for data in response.iter_content(chunk_size=1024):
                    size = f.write(data)
                    bar.update(size)
            
            return filepath
        except Exception as e:
            print(f"HTTP下载失败: {e}")
            return ""
    
    def download_magnet(self, magnet_link: str, filename: Optional[str] = None) -> str:
        """下载磁力链接资源"""
        try:
            # 使用aria2c或其他下载工具下载磁力链接
            # 这里需要安装aria2c
            if not filename:
                filename = f"magnet_{hashlib.md5(magnet_link.encode()).hexdigest()[:8]}"
            filepath = os.path.join(self.download_dir, filename)
            
            # 构建aria2c命令
            cmd = [
                'aria2c',
                '--dir', self.download_dir,
                '--out', filename,
                '--seed-time=0',  # 下载完成后停止做种
                magnet_link
            ]
            
            # 执行命令
            subprocess.run(cmd, check=True, capture_output=True)
            
            # 找到实际下载的文件
            for file in os.listdir(self.download_dir):
                if file.startswith(filename):
                    return os.path.join(self.download_dir, file)
            
            return ""
        except Exception as e:
            print(f"磁力链接下载失败: {e}")
            return ""
    
    def download_bt(self, torrent_file: str, filename: Optional[str] = None) -> str:
        """下载BT种子资源"""
        try:
            # 使用aria2c或其他下载工具下载BT种子
            if not filename:
                filename = os.path.splitext(os.path.basename(torrent_file))[0]
            filepath = os.path.join(self.download_dir, filename)
            
            # 构建aria2c命令
            cmd = [
                'aria2c',
                '--dir', self.download_dir,
                '--out', filename,
                '--seed-time=0',  # 下载完成后停止做种
                torrent_file
            ]
            
            # 执行命令
            subprocess.run(cmd, check=True, capture_output=True)
            
            # 找到实际下载的文件
            for file in os.listdir(self.download_dir):
                if file.startswith(filename):
                    return os.path.join(self.download_dir, file)
            
            return ""
        except Exception as e:
            print(f"BT种子下载失败: {e}")
            return ""
    
    def calculate_md5(self, filepath: str) -> str:
        """计算文件的MD5哈希值"""
        try:
            md5_hash = hashlib.md5()
            with open(filepath, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b''):
                    md5_hash.update(chunk)
            return md5_hash.hexdigest()
        except Exception as e:
            print(f"计算MD5失败: {e}")
            return ""
    
    def get_file_info(self, filepath: str) -> dict:
        """获取文件信息"""
        try:
            import cv2
            import numpy as np
            
            # 尝试使用OpenCV获取视频信息
            cap = cv2.VideoCapture(filepath)
            if cap.isOpened():
                fps = cap.get(cv2.CAP_PROP_FPS)
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                duration = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) / fps) if fps > 0 else 0
                cap.release()
                
                return {
                    'file_size': os.path.getsize(filepath),
                    'resolution': f"{width}x{height}",
                    'duration': duration
                }
            else:
                return {
                    'file_size': os.path.getsize(filepath),
                    'resolution': 'unknown',
                    'duration': 0
                }
        except Exception as e:
            print(f"获取文件信息失败: {e}")
            return {
                'file_size': os.path.getsize(filepath),
                'resolution': 'unknown',
                'duration': 0
            }
    
    def download(self, url: str, file_type: str, filename: Optional[str] = None) -> tuple:
        """根据文件类型选择下载方法"""
        if file_type == 'http' or file_type == 'https':
            filepath = self.download_http(url, filename)
        elif file_type == 'magnet':
            filepath = self.download_magnet(url, filename)
        elif file_type == 'bt':
            filepath = self.download_bt(url, filename)
        else:
            print(f"不支持的文件类型: {file_type}")
            return "", {}
        
        if filepath:
            md5_hash = self.calculate_md5(filepath)
            file_info = self.get_file_info(filepath)
            file_info['md5_hash'] = md5_hash
            return filepath, file_info
        else:
            return "", {}
