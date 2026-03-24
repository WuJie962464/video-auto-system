import os
import subprocess
from moviepy.editor import VideoFileClip, AudioFileClip, CompositeVideoClip, TextClip
from typing import Dict, Any, List, Tuple

class CompilationUtils:
    def __init__(self, output_dir: str = './compilations'):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
    
    def combine_video_audio(self, video_path: str, audio_path: str, output_path: str) -> bool:
        """合成视频和音频"""
        try:
            # 加载视频和音频
            video = VideoFileClip(video_path)
            audio = AudioFileClip(audio_path)
            
            # 调整音频长度以匹配视频
            if audio.duration > video.duration:
                audio = audio.subclip(0, video.duration)
            elif audio.duration < video.duration:
                # 循环音频以匹配视频长度
                loops = int(video.duration / audio.duration) + 1
                audio = audio * loops
                audio = audio.subclip(0, video.duration)
            
            # 替换视频音频
            video = video.set_audio(audio)
            
            # 导出合成后的视频
            video.write_videofile(output_path, codec='libx264', audio_codec='aac')
            
            # 清理
            video.close()
            audio.close()
            
            return True
        except Exception as e:
            print(f"合成视频和音频失败: {e}")
            return False
    
    def add_subtitles(self, video_path: str, subtitles: List[Dict[str, Any]], output_path: str) -> bool:
        """为视频添加字幕"""
        try:
            # 加载视频
            video = VideoFileClip(video_path)
            
            # 创建字幕剪辑
            subtitle_clips = []
            for subtitle in subtitles:
                start_time = subtitle['start_time'] / 1000  # 转换为秒
                end_time = subtitle['end_time'] / 1000
                text = subtitle['content']
                
                # 创建字幕文本剪辑
                txt_clip = TextClip(
                    text,
                    fontsize=24,
                    color='white',
                    font='SimHei',
                    bg_color='black',
                    transparent=True
                ).set_position('bottom').set_start(start_time).set_end(end_time)
                
                subtitle_clips.append(txt_clip)
            
            # 合成视频和字幕
            final_clip = CompositeVideoClip([video] + subtitle_clips)
            
            # 导出视频
            final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')
            
            # 清理
            video.close()
            for clip in subtitle_clips:
                clip.close()
            final_clip.close()
            
            return True
        except Exception as e:
            print(f"添加字幕失败: {e}")
            return False
    
    def add_bgm(self, video_path: str, bgm_path: str, output_path: str, bgm_volume: float = 0.3) -> bool:
        """为视频添加背景音乐"""
        try:
            # 加载视频和BGM
            video = VideoFileClip(video_path)
            bgm = AudioFileClip(bgm_path)
            
            # 调整BGM音量
            bgm = bgm.volumex(bgm_volume)
            
            # 调整BGM长度以匹配视频
            if bgm.duration > video.duration:
                bgm = bgm.subclip(0, video.duration)
            elif bgm.duration < video.duration:
                # 循环BGM以匹配视频长度
                loops = int(video.duration / bgm.duration) + 1
                bgm = bgm * loops
                bgm = bgm.subclip(0, video.duration)
            
            # 混合音频
            video_audio = video.audio
            final_audio = video_audio.volumex(1.0).set_duration(video.duration)
            bgm = bgm.set_duration(video.duration)
            final_audio = final_audio.overlay(bgm)
            
            # 替换视频音频
            video = video.set_audio(final_audio)
            
            # 导出视频
            video.write_videofile(output_path, codec='libx264', audio_codec='aac')
            
            # 清理
            video.close()
            bgm.close()
            video_audio.close()
            final_audio.close()
            
            return True
        except Exception as e:
            print(f"添加背景音乐失败: {e}")
            return False
    
    def compile_video(self, video_path: str, audio_path: str, subtitles: List[Dict[str, Any]], bgm_path: str = None) -> str:
        """编译最终视频：合成视频和音频 -> 添加字幕 -> 添加BGM"""
        try:
            # 生成输出文件名
            base_name = os.path.splitext(os.path.basename(video_path))[0]
            output_path = os.path.join(self.output_dir, f"{base_name}_compiled.mp4")
            
            # 合成视频和音频
            temp_path1 = os.path.join(self.output_dir, f"{base_name}_temp1.mp4")
            if not self.combine_video_audio(video_path, audio_path, temp_path1):
                return ""
            
            # 添加字幕
            temp_path2 = os.path.join(self.output_dir, f"{base_name}_temp2.mp4")
            if not self.add_subtitles(temp_path1, subtitles, temp_path2):
                return ""
            
            # 添加BGM
            if bgm_path:
                final_path = output_path
                if not self.add_bgm(temp_path2, bgm_path, final_path):
                    return ""
            else:
                final_path = temp_path2
                # 重命名文件
                os.rename(temp_path2, output_path)
                final_path = output_path
            
            # 清理临时文件
            if os.path.exists(temp_path1):
                os.remove(temp_path1)
            if os.path.exists(temp_path2) and temp_path2 != final_path:
                os.remove(temp_path2)
            
            return final_path
        except Exception as e:
            print(f"编译视频失败: {e}")
            return ""
    
    def check_copyright(self, video_path: str) -> Dict[str, Any]:
        """检查版权"""
        try:
            # 这里使用简单的方法，实际应用中可能需要调用专门的版权检测服务
            # 模拟版权检查结果
            result = {
                "status": "passed",
                "message": "未检测到版权问题",
                "confidence": 0.95
            }
            return result
        except Exception as e:
            print(f"版权检查失败: {e}")
            return {
                "status": "failed",
                "message": "版权检查失败",
                "error": str(e)
            }
    
    def check_content(self, video_path: str, script_content: str) -> Dict[str, Any]:
        """检查内容合规性"""
        try:
            # 这里使用简单的方法，实际应用中可能需要调用专门的内容检测服务
            # 模拟内容检查结果
            result = {
                "status": "passed",
                "message": "未检测到违规内容",
                "confidence": 0.98
            }
            return result
        except Exception as e:
            print(f"内容检查失败: {e}")
            return {
                "status": "failed",
                "message": "内容检查失败",
                "error": str(e)
            }
    
    def check_platform_rules(self, video_path: str) -> Dict[str, Any]:
        """检查平台规则"""
        try:
            # 这里使用简单的方法，实际应用中可能需要根据平台规则进行检查
            # 模拟平台规则检查结果
            result = {
                "status": "passed",
                "message": "符合平台规则",
                "confidence": 0.96
            }
            return result
        except Exception as e:
            print(f"平台规则检查失败: {e}")
            return {
                "status": "failed",
                "message": "平台规则检查失败",
                "error": str(e)
            }
    
    def run_compliance_checks(self, video_path: str, script_content: str) -> Dict[str, Any]:
        """运行所有合规检查"""
        try:
            checks = {
                "copyright": self.check_copyright(video_path),
                "content": self.check_content(video_path, script_content),
                "platform": self.check_platform_rules(video_path)
            }
            
            # 检查是否所有检查都通过
            all_passed = all(check['status'] == 'passed' for check in checks.values())
            
            return {
                "all_passed": all_passed,
                "checks": checks
            }
        except Exception as e:
            print(f"运行合规检查失败: {e}")
            return {
                "all_passed": False,
                "error": str(e)
            }
