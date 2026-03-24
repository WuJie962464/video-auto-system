import os
import openai
import requests
import json
from moviepy.editor import VideoFileClip
from typing import Dict, Any, List, Tuple

class AIUtils:
    def __init__(self, openai_api_key: str):
        openai.api_key = openai_api_key
        self.output_dir = './ai_output'
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_script(self, video_path: str, style: str) -> str:
        """根据视频内容生成解说文案"""
        try:
            # 提取视频信息
            video = VideoFileClip(video_path)
            duration = video.duration
            video.close()
            
            # 根据视频时长生成合适长度的文案
            word_count = int(duration * 2)  # 假设平均每秒2个字
            
            # 构建提示词
            prompt = f"请为一段{duration:.1f}秒的视频生成{style}风格的解说文案，字数约{word_count}字。文案要生动有趣，符合视频内容，适合配音。"
            
            # 调用OpenAI API生成文案
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "你是一个专业的视频解说文案生成器，擅长根据视频内容生成生动有趣的解说文案。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500
            )
            
            script = response.choices[0].message.content.strip()
            return script
        except Exception as e:
            print(f"生成文案失败: {e}")
            return ""
    
    def generate_dubbing(self, script: str, voice_type: str, speed: float = 1.0, pitch: float = 1.0) -> str:
        """根据文案生成配音"""
        try:
            # 这里使用OpenAI的TTS API
            # 实际应用中可能需要使用其他TTS服务
            response = openai.Audio.create(
                model="tts-1",
                voice="alloy",  # 可以根据voice_type选择不同的声音
                input=script,
                speed=speed
            )
            
            # 保存音频文件
            audio_path = os.path.join(self.output_dir, f"dubbing_{hash(script)[:8]}.mp3")
            with open(audio_path, "wb") as f:
                f.write(response.audio)
            
            return audio_path
        except Exception as e:
            print(f"生成配音失败: {e}")
            return ""
    
    def generate_subtitles(self, audio_path: str, language: str = "zh") -> List[Dict[str, Any]]:
        """根据音频生成字幕"""
        try:
            # 这里使用OpenAI的Whisper API
            with open(audio_path, "rb") as f:
                response = openai.Audio.transcribe(
                    model="whisper-1",
                    file=f,
                    language=language,
                    response_format="verbose_json"
                )
            
            subtitles = []
            for segment in response.segments:
                subtitle = {
                    "content": segment.text,
                    "start_time": int(segment.start * 1000),  # 转换为毫秒
                    "end_time": int(segment.end * 1000)
                }
                subtitles.append(subtitle)
            
            return subtitles
        except Exception as e:
            print(f"生成字幕失败: {e}")
            return []
    
    def process_video_ai(self, video_path: str, script_style: str, voice_type: str, speed: float = 1.0, pitch: float = 1.0) -> Tuple[str, str, List[Dict[str, Any]]]:
        """处理视频的AI相关任务：生成文案 -> 生成配音 -> 生成字幕"""
        try:
            # 生成文案
            script = self.generate_script(video_path, script_style)
            if not script:
                return "", "", []
            
            # 生成配音
            audio_path = self.generate_dubbing(script, voice_type, speed, pitch)
            if not audio_path:
                return script, "", []
            
            # 生成字幕
            subtitles = self.generate_subtitles(audio_path)
            
            return script, audio_path, subtitles
        except Exception as e:
            print(f"处理AI任务失败: {e}")
            return "", "", []
