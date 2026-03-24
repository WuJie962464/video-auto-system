<<<<<<< HEAD
# 影视内容自动生产系统

## 项目概述

影视内容自动生产系统是一套集「影视资源自动爬取 - 智能剪辑 - AI 配音字幕 - 合规审核 - 抖音自动发布 - 数据回流优化」于一体的全链路自动化系统。该系统旨在实现影视内容从资源获取到抖音发布的全流程无人值守自动化，降低运营门槛，提升内容产出效率与标准化程度。

## 核心功能

1. **系统管理与任务配置中心**：权限管理、基础参数配置、自动化任务规则配置
2. **影视资源爬取与预处理**：多站点资源爬取、多协议下载、资源预处理与去重
3. **智能视频剪辑**：视频内容智能理解、自动化剪辑处理、画面优化
4. **AI 解说文案、配音与字幕**：AI 脚本生成、AI 配音、自动字幕生成
5. **视频合成与合规审核**：视频合成输出、多层级合规审核
6. **抖音账号管理与自动发布**：账号授权管理、自动发布、定时发布
7. **发布数据回流与运营分析**：作品数据自动回流、运营分析与报表、内容推荐

## 技术栈

- **后端**：Python、FastAPI、PostgreSQL、Redis、Celery
- **前端**：React、Tailwind CSS、Vite
- **AI**：OpenAI API
- **视频处理**：FFmpeg、moviepy
- **爬虫**：Scrapy、BeautifulSoup
- **部署**：Docker

## 安装与部署

### 环境要求

- Python 3.8+
- PostgreSQL 12+
- Redis 6+
- Node.js 16+

### 后端安装

1. 克隆项目
   ```bash
   git clone https://github.com/yourusername/video-auto-system.git
   cd video-auto-system/backend
   ```

2. 安装依赖
   ```bash
   pip install -r requirements.txt
   ```

3. 配置环境变量
   ```bash
   cp .env.example .env
   # 编辑 .env 文件，填写数据库连接信息、API 密钥等
   ```

4. 启动数据库
   ```bash
   # 启动 PostgreSQL 和 Redis
   docker-compose up -d
   ```

5. 初始化数据库
   ```bash
   python -m app.core.database
   ```

6. 启动后端服务
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

### 前端安装

1. 进入前端目录
   ```bash
   cd ../frontend
   ```

2. 安装依赖
   ```bash
   npm install
   ```

3. 启动前端开发服务器
   ```bash
   npm run dev
   ```

## 使用指南

1. **系统管理**：登录系统后，在「系统管理」页面配置系统参数、管理用户权限。
2. **任务配置**：在「任务配置」页面创建自动化任务，设置爬取、剪辑、配音、发布规则。
3. **资源管理**：在「资源管理」页面查看和管理爬取的影视资源。
4. **视频处理**：在「视频处理」页面查看和管理正在处理的视频。
5. **抖音发布**：在「抖音发布」页面管理抖音账号，发布视频。
6. **数据分析**：在「数据分析」页面查看发布数据、生成报表、获取内容推荐。

## 接口文档

启动后端服务后，可通过以下地址访问 API 文档：
- Swagger UI：http://localhost:8000/docs
- ReDoc：http://localhost:8000/redoc

## 注意事项

1. **合规性**：使用本系统时，请遵守相关法律法规和平台规则，确保内容合规。
2. **资源使用**：爬取资源时，请尊重目标站点的 robots 协议，避免对目标站点造成服务器压力。
3. **API 密钥**：请妥善保管 API 密钥，避免泄露。
4. **性能优化**：对于大量视频处理，建议配置足够的服务器资源。

## 许可证

本项目采用 MIT 许可证。
=======
# video-auto-system
Learn to use ai to complete video-auto-system
>>>>>>> ab63768f0c47c7afe7302223c535e4af9a3fe6c0
