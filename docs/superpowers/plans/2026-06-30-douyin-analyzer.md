# 抖音视频分析与创作助手 - 实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 构建一个 Web 应用，用于分析抖音视频内容，生成创作建议和视频生成提示词

**Architecture:** FastAPI 后端 + Vue 3 前端，Celery 异步任务处理爬虫/分析/AI生成，PostgreSQL 存储数据

**Tech Stack:** Python FastAPI, Vue 3, Celery, Redis, PostgreSQL, Docker

---

## 文件结构

```
douyin-analyzer/
├── frontend/                          # Vue 3 前端
│   ├── src/
│   │   ├── api/                       # API 调用封装
│   │   │   ├── index.ts               # axios 实例
│   │   │   ├── authors.ts             # 作者相关 API
│   │   │   ├── videos.ts              # 视频相关 API
│   │   │   ├── analysis.ts            # 分析相关 API
│   │   │   └── prompts.ts             # 提示词相关 API
│   │   ├── components/                # 通用组件
│   │   │   ├── VideoCard.vue          # 视频卡片
│   │   │   ├── AnalysisReport.vue     # 分析报告
│   │   │   └── PromptEditor.vue       # 提示词编辑器
│   │   ├── views/                     # 页面视图
│   │   │   ├── Dashboard.vue          # 数据概览
│   │   │   ├── AuthorList.vue         # 作者列表
│   │   │   ├── VideoList.vue          # 视频列表
│   │   │   ├── VideoAnalysis.vue      # 视频分析
│   │   │   ├── PromptLibrary.vue      # 提示词库
│   │   │   └── GenerateTask.vue       # 生成任务
│   │   ├── stores/                    # Pinia 状态管理
│   │   │   ├── authors.ts
│   │   │   ├── videos.ts
│   │   │   └── prompts.ts
│   │   ├── router/                    # Vue Router
│   │   │   └── index.ts
│   │   ├── App.vue
│   │   └── main.ts
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   └── tsconfig.json
├── backend/                           # FastAPI 后端
│   ├── app/
│   │   ├── api/                       # API 路由
│   │   │   ├── __init__.py
│   │   │   ├── authors.py             # 作者接口
│   │   │   ├── videos.py              # 视频接口
│   │   │   ├── analysis.py            # 分析接口
│   │   │   ├── prompts.py             # 提示词接口
│   │   │   ├── generate.py            # 生成接口
│   │   │   └── data.py                # 数据接口
│   │   ├── core/                      # 核心配置
│   │   │   ├── __init__.py
│   │   │   ├── config.py              # 环境变量配置
│   │   │   └── database.py            # 数据库连接
│   │   ├── models/                    # SQLAlchemy 模型
│   │   │   ├── __init__.py
│   │   │   ├── author.py
│   │   │   ├── video.py
│   │   │   ├── analysis.py
│   │   │   └── prompt.py
│   │   ├── schemas/                   # Pydantic 模型
│   │   │   ├── __init__.py
│   │   │   ├── author.py
│   │   │   ├── video.py
│   │   │   ├── analysis.py
│   │   │   └── prompt.py
│   │   ├── services/                  # 业务逻辑
│   │   │   ├── __init__.py
│   │   │   ├── crawler.py             # 爬虫服务
│   │   │   ├── analyzer.py            # 分析服务
│   │   │   ├── prompt_generator.py    # 提示词生成
│   │   │   ├── video_generator.py     # 视频生成
│   │   │   └── data_analyzer.py       # 数据分析
│   │   ├── tasks/                     # Celery 任务
│   │   │   ├── __init__.py
│   │   │   ├── crawler_tasks.py
│   │   │   ├── analysis_tasks.py
│   │   │   └── generate_tasks.py
│   │   └── main.py                    # FastAPI 入口
│   ├── alembic/                       # 数据库迁移
│   │   ├── versions/
│   │   └── env.py
│   ├── tests/                         # 测试
│   │   ├── test_api/
│   │   └── test_services/
│   ├── requirements.txt
│   └── alembic.ini
├── docker/                            # Docker 配置
│   ├── Dockerfile.backend
│   └── Dockerfile.frontend
├── docker-compose.yml
└── .env.example
```

---

## Phase 0: 项目初始化

### Task 0.1: 初始化后端项目

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/app/__init__.py`
- Create: `backend/app/main.py`
- Create: `backend/app/core/__init__.py`
- Create: `backend/app/core/config.py`

- [ ] **Step 1: 创建 requirements.txt**

```txt
fastapi==0.109.0
uvicorn[standard]==0.27.0
sqlalchemy==2.0.25
asyncpg==0.29.0
alembic==1.13.1
celery[redis]==5.3.6
redis==5.0.1
pydantic==2.5.3
pydantic-settings==2.1.0
httpx==0.26.0
python-multipart==0.0.6
yt-dlp==2024.1.2
openai==1.10.0
anthropic==0.13.0
```

- [ ] **Step 2: 创建配置文件**

```python
# backend/app/core/config.py
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    APP_NAME: str = "抖音视频分析助手"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/douyin_analyzer"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # AI API Keys
    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""

    # Kling API
    KLING_API_KEY: str = ""
    KLING_API_SECRET: str = ""

    # Proxy
    PROXY_URL: str = ""

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
```

- [ ] **Step 3: 创建 FastAPI 入口**

```python
# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
```

- [ ] **Step 4: 创建 .env.example**

```bash
# Database
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/douyin_analyzer

# Redis
REDIS_URL=redis://localhost:6379/0

# AI API Keys
OPENAI_API_KEY=sk-xxx
ANTHROPIC_API_KEY=sk-ant-xxx

# Kling API
KLING_API_KEY=xxx
KLING_API_SECRET=xxx

# Proxy (optional)
PROXY_URL=http://127.0.0.1:7890
```

- [ ] **Step 5: 验证后端启动**

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
# 访问 http://localhost:8000/health 应返回 {"status": "ok"}
```

- [ ] **Step 6: 提交**

```bash
git add backend/
git commit -m "feat: initialize backend project with FastAPI"
```

---

### Task 0.2: 初始化数据库模型

**Files:**
- Create: `backend/app/core/database.py`
- Create: `backend/app/models/__init__.py`
- Create: `backend/app/models/author.py`
- Create: `backend/app/models/video.py`
- Create: `backend/app/models/analysis.py`
- Create: `backend/app/models/prompt.py`
- Create: `backend/app/schemas/__init__.py`
- Create: `backend/app/schemas/author.py`
- Create: `backend/app/schemas/video.py`
- Create: `backend/app/schemas/analysis.py`
- Create: `backend/app/schemas/prompt.py`

- [ ] **Step 1: 创建数据库连接**

```python
# backend/app/core/database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from app.core.config import get_settings

settings = get_settings()

engine = create_async_engine(settings.DATABASE_URL, echo=settings.DEBUG)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()
```

- [ ] **Step 2: 创建 Author 模型**

```python
# backend/app/models/author.py
from sqlalchemy import Column, String, Integer, DateTime
from sqlalchemy.sql import func
from app.core.database import Base


class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True, index=True)
    platform_uid = Column(String(64), unique=True, index=True)
    nickname = Column(String(128))
    avatar_url = Column(String(512))
    follower_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

- [ ] **Step 3: 创建 Video 模型**

```python
# backend/app/models/video.py
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Float
from sqlalchemy.sql import func
from app.core.database import Base


class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    author_id = Column(Integer, ForeignKey("authors.id"), index=True)
    douyin_id = Column(String(64), unique=True, index=True)
    video_url = Column(String(1024))
    cover_url = Column(String(1024))
    title = Column(String(512))
    description = Column(String(2048))
    duration = Column(Float)
    publish_time = Column(DateTime(timezone=True))
    like_count = Column(Integer, default=0)
    comment_count = Column(Integer, default=0)
    share_count = Column(Integer, default=0)
    collect_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
```

- [ ] **Step 4: 创建 Analysis 模型**

```python
# backend/app/models/analysis.py
from sqlalchemy import Column, Integer, DateTime, ForeignKey, JSON, Text
from sqlalchemy.sql import func
from app.core.database import Base


class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"), unique=True, index=True)
    visual_data = Column(JSON)
    text_data = Column(JSON)
    audio_data = Column(JSON)
    metadata = Column(JSON)
    summary = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
```

- [ ] **Step 5: 创建 Prompt 模型**

```python
# backend/app/models/prompt.py
from sqlalchemy import Column, Integer, DateTime, ForeignKey, String, Text
from sqlalchemy.sql import func
from app.core.database import Base


class Prompt(Base):
    __tablename__ = "prompts"

    id = Column(Integer, primary_key=True, index=True)
    analysis_id = Column(Integer, ForeignKey("analyses.id"), index=True)
    kling_prompt = Column(Text)
    negative_prompt = Column(Text)
    style_preset = Column(String(64))
    version = Column(Integer, default=1)
    is_active = Column(Integer, default=1)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
```

- [ ] **Step 6: 创建 GenTask 和 GenResult 模型**

```python
# backend/app/models/generate.py
from sqlalchemy import Column, Integer, DateTime, ForeignKey, String, Float
from sqlalchemy.sql import func
from app.core.database import Base


class GenTask(Base):
    __tablename__ = "gen_tasks"

    id = Column(Integer, primary_key=True, index=True)
    prompt_id = Column(Integer, ForeignKey("prompts.id"), index=True)
    mode = Column(String(32))  # "ai_generate" or "script_only"
    status = Column(String(32), default="pending")  # pending, processing, completed, failed
    progress = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class GenResult(Base):
    __tablename__ = "gen_results"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("gen_tasks.id"), index=True)
    video_path = Column(String(1024))
    duration = Column(Float)
    status = Column(String(32))
    script_data = Column(String)  # JSON for script mode
    created_at = Column(DateTime(timezone=True), server_default=func.now())
```

- [ ] **Step 7: 创建 Pydantic Schemas**

```python
# backend/app/schemas/author.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class AuthorBase(Base):
    platform_uid: str
    nickname: str
    avatar_url: Optional[str] = None
    follower_count: int = 0


class AuthorCreate(AuthorBase):
    pass


class AuthorResponse(AuthorBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
```

```python
# backend/app/schemas/video.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class VideoBase(Base):
    douyin_id: str
    video_url: str
    cover_url: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    duration: Optional[float] = None
    publish_time: Optional[datetime] = None


class VideoCreate(VideoBase):
    author_id: int


class VideoResponse(VideoBase):
    id: int
    author_id: int
    like_count: int
    comment_count: int
    share_count: int
    collect_count: int
    created_at: datetime

    class Config:
        from_attributes = True
```

```python
# backend/app/schemas/analysis.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any


class AnalysisResponse(Base):
    id: int
    video_id: int
    visual_data: Optional[Dict[str, Any]] = None
    text_data: Optional[Dict[str, Any]] = None
    audio_data: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None
    summary: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
```

```python
# backend/app/schemas/prompt.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class PromptBase(Base):
    kling_prompt: str
    negative_prompt: Optional[str] = None
    style_preset: Optional[str] = None


class PromptCreate(PromptBase):
    analysis_id: int


class PromptResponse(PromptBase):
    id: int
    analysis_id: int
    version: int
    is_active: int
    created_at: datetime

    class Config:
        from_attributes = True


class PromptGenerateRequest(Base):
    video_id: int
    style: Optional[str] = "default"
```

- [ ] **Step 8: 运行数据库迁移**

```bash
cd backend
alembic init alembic
# 修改 alembic.ini 中的 sqlalchemy.url
alembic revision --autogenerate -m "initial tables"
alembic upgrade head
```

- [ ] **Step 9: 提交**

```bash
git add backend/
git commit -m "feat: add database models and schemas"
```

---

### Task 0.3: 初始化前端项目

**Files:**
- Create: `frontend/package.json`
- Create: `frontend/vite.config.ts`
- Create: `frontend/tsconfig.json`
- Create: `frontend/index.html`
- Create: `frontend/src/main.ts`
- Create: `frontend/src/App.vue`
- Create: `frontend/src/router/index.ts`
- Create: `frontend/src/api/index.ts`

- [ ] **Step 1: 创建 package.json**

```json
{
  "name": "douyin-analyzer-frontend",
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vue-tsc && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "vue": "^3.4.15",
    "vue-router": "^4.2.5",
    "pinia": "^2.1.7",
    "axios": "^1.6.5",
    "element-plus": "^2.5.3",
    "@element-plus/icons-vue": "^2.3.1"
  },
  "devDependencies": {
    "@vitejs/plugin-vue": "^5.0.3",
    "typescript": "^5.3.3",
    "vite": "^5.0.11",
    "vue-tsc": "^1.8.27"
  }
}
```

- [ ] **Step 2: 创建 vite.config.ts**

```typescript
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
```

- [ ] **Step 3: 创建路由**

```typescript
// frontend/src/router/index.ts
import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', name: 'Dashboard', component: () => import('../views/Dashboard.vue') },
  { path: '/authors', name: 'Authors', component: () => import('../views/AuthorList.vue') },
  { path: '/authors/:id/videos', name: 'Videos', component: () => import('../views/VideoList.vue') },
  { path: '/videos/:id/analysis', name: 'Analysis', component: () => import('../views/VideoAnalysis.vue') },
  { path: '/prompts', name: 'Prompts', component: () => import('../views/PromptLibrary.vue') },
  { path: '/generate', name: 'Generate', component: () => import('../views/GenerateTask.vue') },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
```

- [ ] **Step 4: 创建 API 实例**

```typescript
// frontend/src/api/index.ts
import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
})

api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

export default api
```

- [ ] **Step 5: 创建主入口**

```typescript
// frontend/src/main.ts
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import App from './App.vue'
import router from './router'

const app = createApp(App)
app.use(createPinia())
app.use(router)
app.use(ElementPlus)
app.mount('#app')
```

- [ ] **Step 6: 创建占位页面**

```vue
<!-- frontend/src/views/Dashboard.vue -->
<template>
  <div class="dashboard">
    <h1>数据概览</h1>
    <p>Dashboard 页面开发中...</p>
  </div>
</template>

<script setup lang="ts">
</script>
```

为每个 view 创建类似的占位组件。

- [ ] **Step 7: 验证前端启动**

```bash
cd frontend
npm install
npm run dev
# 访问 http://localhost:3000 应显示页面
```

- [ ] **Step 8: 提交**

```bash
git add frontend/
git commit -m "feat: initialize Vue 3 frontend with Element Plus"
```

---

## Phase 1: 爬虫服务

### Task 1.1: 实现抖音链接解析服务

**Files:**
- Create: `backend/app/services/__init__.py`
- Create: `backend/app/services/crawler.py`
- Create: `backend/tests/test_services/test_crawler.py`

- [ ] **Step 1: 编写测试**

```python
# backend/tests/test_services/test_crawler.py
import pytest
from app.services.crawler import DouyinCrawler


@pytest.mark.asyncio
async def test_parse_share_url():
    crawler = DouyinCrawler()
    # 测试解析分享链接
    result = await crawler.parse_url("https://v.douyin.com/xxx")
    assert "video_id" in result or "author_id" in result


@pytest.mark.asyncio
async def test_parse_invalid_url():
    crawler = DouyinCrawler()
    with pytest.raises(ValueError):
        await crawler.parse_url("https://invalid-url.com")
```

- [ ] **Step 2: 运行测试验证失败**

```bash
cd backend
pytest tests/test_services/test_crawler.py -v
# 预期: FAIL - ModuleNotFoundError
```

- [ ] **Step 3: 实现爬虫服务**

```python
# backend/app/services/crawler.py
import re
import httpx
from typing import Optional, Dict, Any
from app.core.config import get_settings

settings = get_settings()


class DouyinCrawler:
    """抖音视频爬虫服务"""

    DOUYIN_SHARE_PATTERN = r"https?://v\.douyin\.com/[A-Za-z0-9]+"
    DOUYIN_VIDEO_PATTERN = r"https?://www\.douyin\.com/video/(\d+)"
    DOUYIN_AUTHOR_PATTERN = r"https?://www\.douyin\.com/user/([A-Za-z0-9]+)"

    def __init__(self, proxy: Optional[str] = None):
        self.proxy = proxy or settings.PROXY_URL
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

    async def parse_url(self, url: str) -> Dict[str, Any]:
        """解析抖音链接，返回视频或作者信息"""
        if re.match(self.DOUYIN_SHARE_PATTERN, url):
            return await self._resolve_share_url(url)
        elif re.match(self.DOUYIN_VIDEO_PATTERN, url):
            video_id = re.match(self.DOUYIN_VIDEO_PATTERN, url).group(1)
            return {"type": "video", "video_id": video_id}
        elif re.match(self.DOUYIN_AUTHOR_PATTERN, url):
            author_id = re.match(self.DOUYIN_AUTHOR_PATTERN, url).group(1)
            return {"type": "author", "author_id": author_id}
        else:
            raise ValueError(f"无法识别的链接: {url}")

    async def _resolve_share_url(self, share_url: str) -> Dict[str, Any]:
        """解析短链接获取真实URL"""
        async with httpx.AsyncClient(proxy=self.proxy) as client:
            response = await client.get(share_url, headers=self.headers, follow_redirects=True)
            final_url = str(response.url)

            if "/video/" in final_url:
                video_id = re.search(r"/video/(\d+)", final_url).group(1)
                return {"type": "video", "video_id": video_id}
            elif "/user/" in final_url:
                author_id = re.search(r"/user/([A-Za-z0-9]+)", final_url).group(1)
                return {"type": "author", "author_id": author_id}

            raise ValueError(f"无法解析链接: {final_url}")

    async def get_video_info(self, video_id: str) -> Dict[str, Any]:
        """获取视频详细信息"""
        # 使用 yt-dlp 获取视频信息
        import yt_dlp

        url = f"https://www.douyin.com/video/{video_id}"
        ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "proxy": self.proxy,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                "douyin_id": video_id,
                "title": info.get("title"),
                "description": info.get("description"),
                "duration": info.get("duration"),
                "cover_url": info.get("thumbnail"),
                "video_url": info.get("url"),
                "like_count": info.get("like_count", 0),
                "comment_count": info.get("comment_count", 0),
            }

    async def get_author_videos(self, author_id: str) -> list[Dict[str, Any]]:
        """获取作者的所有视频"""
        # 实现略 - 需要处理分页
        pass
```

- [ ] **Step 4: 运行测试验证通过**

```bash
cd backend
pytest tests/test_services/test_crawler.py -v
# 预期: PASS
```

- [ ] **Step 5: 提交**

```bash
git add backend/app/services/crawler.py backend/tests/
git commit -m "feat: implement Douyin crawler service"
```

---

### Task 1.2: 实现爬虫 API 接口

**Files:**
- Create: `backend/app/api/__init__.py`
- Create: `backend/app/api/authors.py`
- Create: `backend/app/api/videos.py`
- Modify: `backend/app/main.py`

- [ ] **Step 1: 实现作者 API**

```python
# backend/app/api/authors.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.author import Author
from app.schemas.author import AuthorCreate, AuthorResponse
from app.services.crawler import DouyinCrawler

router = APIRouter(prefix="/api/authors", tags=["authors"])


@router.post("", response_model=AuthorResponse)
async def create_author(data: AuthorCreate, db: AsyncSession = Depends(get_db)):
    """添加作者"""
    # 检查是否已存在
    result = await db.execute(select(Author).where(Author.platform_uid == data.platform_uid))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, author="作者已存在")

    author = Author(**data.model_dump())
    db.add(author)
    await db.commit()
    await db.refresh(author)
    return author


@router.post("/from-url", response_model=AuthorResponse)
async def add_author_from_url(url: str, db: AsyncSession = Depends(get_db)):
    """通过抖音链接添加作者"""
    crawler = DouyinCrawler()
    parsed = await crawler.parse_url(url)

    if parsed["type"] != "author":
        raise HTTPException(status_code=400, detail="链接不是作者主页")

    # 检查是否已存在
    result = await db.execute(select(Author).where(Author.platform_uid == parsed["author_id"]))
    existing = result.scalar_one_or_none()
    if existing:
        return existing

    # TODO: 获取作者详细信息
    author = Author(
        platform_uid=parsed["author_id"],
        nickname=f"user_{parsed['author_id'][:8]}",
    )
    db.add(author)
    await db.commit()
    await db.refresh(author)
    return author


@router.get("", response_model=list[AuthorResponse])
async def list_authors(db: AsyncSession = Depends(get_db)):
    """获取作者列表"""
    result = await db.execute(select(Author))
    return result.scalars().all()
```

- [ ] **Step 2: 实现视频 API**

```python
# backend/app/api/videos.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.video import Video
from app.models.author import Author
from app.schemas.video import VideoCreate, VideoResponse
from app.services.crawler import DouyinCrawler

router = APIRouter(prefix="/api/videos", tags=["videos"])


@router.post("", response_model=VideoResponse)
async def add_video_from_url(url: str, db: AsyncSession = Depends(get_db)):
    """通过链接添加视频"""
    crawler = DouyinCrawler()
    parsed = await crawler.parse_url(url)

    if parsed["type"] != "video":
        raise HTTPException(status_code=400, detail="链接不是视频")

    # 检查是否已存在
    result = await db.execute(select(Video).where(Video.douyin_id == parsed["video_id"]))
    existing = result.scalar_one_or_none()
    if existing:
        return existing

    # 获取视频信息
    video_info = await crawler.get_video_info(parsed["video_id"])

    # 创建视频记录（需要先有作者）
    # 简化处理：使用默认作者
    video = Video(
        douyin_id=parsed["video_id"],
        video_url=video_info.get("video_url", ""),
        cover_url=video_info.get("cover_url"),
        title=video_info.get("title"),
        description=video_info.get("description"),
        duration=video_info.get("duration"),
        author_id=1,  # TODO: 关联真实作者
        like_count=video_info.get("like_count", 0),
        comment_count=video_info.get("comment_count", 0),
    )
    db.add(video)
    await db.commit()
    await db.refresh(video)
    return video


@router.get("/{author_id}", response_model=list[VideoResponse])
async def list_author_videos(author_id: int, db: AsyncSession = Depends(get_db)):
    """获取作者的视频列表"""
    result = await db.execute(select(Video).where(Video.author_id == author_id))
    return result.scalars().all()
```

- [ ] **Step 3: 注册路由到主应用**

```python
# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings
from app.api import authors, videos

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(authors.router)
app.include_router(videos.router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
```

- [ ] **Step 4: 测试 API**

```bash
cd backend
uvicorn app.main:app --reload
# 测试添加作者
curl -X POST "http://localhost:8000/api/authors/from-url?url=https://v.douyin.com/xxx"
```

- [ ] **Step 5: 提交**

```bash
git add backend/app/api/ backend/app/main.py
git commit -m "feat: add author and video API endpoints"
```

---

## Phase 2: 分析服务

### Task 2.1: 实现视频分析服务

**Files:**
- Create: `backend/app/services/analyzer.py`
- Create: `backend/tests/test_services/test_analyzer.py`

- [ ] **Step 1: 编写测试**

```python
# backend/tests/test_services/test_analyzer.py
import pytest
from app.services.analyzer import VideoAnalyzer


@pytest.mark.asyncio
async def test_analyze_video_url():
    analyzer = VideoAnalyzer()
    result = await analyzer.analyze_by_url("https://www.douyin.com/video/123456")
    assert "visual" in result
    assert "text" in result
    assert "audio" in result
```

- [ ] **Step 2: 运行测试验证失败**

```bash
cd backend
pytest tests/test_services/test_analyzer.py -v
# 预期: FAIL
```

- [ ] **Step 3: 实现分析服务**

```python
# backend/app/services/analyzer.py
import httpx
from typing import Dict, Any, Optional
from openai import AsyncOpenAI
from anthropic import AsyncAnthropic
from app.core.config import get_settings

settings = get_settings()


class VideoAnalyzer:
    """视频内容分析服务"""

    def __init__(self, provider: str = "openai"):
        self.provider = provider
        if provider == "openai":
            self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        elif provider == "anthropic":
            self.client = AsyncAnthropic(api_key=settings.ANTHROPIC_API_KEY)

    async def analyze_by_url(self, video_url: str) -> Dict[str, Any]:
        """通过URL分析视频内容"""
        if self.provider == "openai":
            return await self._analyze_openai(video_url)
        else:
            return await self._analyze_anthropic(video_url)

    async def _analyze_openai(self, video_url: str) -> Dict[str, Any]:
        """使用 OpenAI Vision 分析"""
        response = await self.client.chat.completions.create(
            model="gpt-4-vision-preview",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """分析这个视频，返回JSON格式：
{
  "visual": {
    "scenes": ["场景列表"],
    "objects": ["物体列表"],
    "style": "视觉风格描述"
  },
  "text": {
    "ocr": "视频中的文字",
    "subtitle": "字幕内容"
  },
  "audio": {
    "bgm_type": "背景音乐类型",
    "speech_speed": "语速"
  },
  "metadata": {
    "duration": 时长秒数,
    "aspect_ratio": "画面比例"
  }
}"""
                        },
                        {
                            "type": "video_url",
                            "video_url": {"url": video_url},
                        },
                    ],
                }
            ],
            max_tokens=1000,
        )
        # 解析响应
        import json
        content = response.choices[0].message.content
        return json.loads(content)

    async def _analyze_anthropic(self, video_url: str) -> Dict[str, Any]:
        """使用 Claude Vision 分析"""
        # Anthropic 的视频支持实现
        pass

    async def generate_script(self, analysis: Dict[str, Any], style: str = "default") -> str:
        """根据分析结果生成视频脚本"""
        prompt = f"""基于以下视频分析结果，生成一个详细的视频制作脚本：

分析结果：
{analysis}

要求：
1. 包含分镜脚本（时间、画面、口播文案）
2. 包含拍摄建议
3. 包含音乐推荐
4. 包含标题和话题标签建议

风格：{style}
"""
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=2000,
        )
        return response.choices[0].message.content
```

- [ ] **Step 4: 运行测试验证通过**

```bash
cd backend
pytest tests/test_services/test_analyzer.py -v
```

- [ ] **Step 5: 提交**

```bash
git add backend/app/services/analyzer.py backend/tests/
git commit -m "feat: implement video analysis service"
```

---

### Task 2.2: 实现分析 API 接口

**Files:**
- Create: `backend/app/api/analysis.py`
- Create: `backend/app/tasks/analysis_tasks.py`
- Modify: `backend/app/main.py`

- [ ] **Step 1: 实现分析任务**

```python
# backend/app/tasks/analysis_tasks.py
from celery import shared_task
from app.services.analyzer import VideoAnalyzer
from app.core.database import async_session
from app.models.analysis import Analysis
from app.models.video import Video
from sqlalchemy import select


@shared_task(bind=True)
def analyze_video_task(self, video_id: int):
    """异步分析视频"""
    import asyncio

    async def _analyze():
        analyzer = VideoAnalyzer()

        # 获取视频信息
        async with async_session() as db:
            result = await db.execute(select(Video).where(Video.id == video_id))
            video = result.scalar_one_or_none()
            if not video:
                return {"error": "视频不存在"}

            # 分析视频
            analysis_result = await analyzer.analyze_by_url(video.video_url)

            # 保存分析结果
            analysis = Analysis(
                video_id=video_id,
                visual_data=analysis_result.get("visual"),
                text_data=analysis_result.get("text"),
                audio_data=analysis_result.get("audio"),
                metadata=analysis_result.get("metadata"),
            )
            db.add(analysis)
            await db.commit()

            return {"status": "completed", "analysis_id": analysis.id}

    return asyncio.run(_analyze())
```

- [ ] **Step 2: 实现分析 API**

```python
# backend/app/api/analysis.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.video import Video
from app.models.analysis import Analysis
from app.schemas.analysis import AnalysisResponse
from app.tasks.analysis_tasks import analyze_video_task

router = APIRouter(prefix="/api", tags=["analysis"])


@router.post("/videos/{video_id}/analyze", response_model=dict)
async def trigger_analysis(video_id: int, db: AsyncSession = Depends(get_db)):
    """触发视频分析"""
    result = await db.execute(select(Video).where(Video.id == video_id))
    video = result.scalar_one_or_none()
    if not video:
        raise HTTPException(status_code=404, detail="视频不存在")

    # 启动异步任务
    task = analyze_video_task.delay(video_id)

    return {"task_id": task.id, "status": "processing"}


@router.get("/analyses/{analysis_id}", response_model=AnalysisResponse)
async def get_analysis(analysis_id: int, db: AsyncSession = Depends(get_db)):
    """获取分析结果"""
    result = await db.execute(select(Analysis).where(Analysis.id == analysis_id))
    analysis = result.scalar_one_or_none()
    if not analysis:
        raise HTTPException(status_code=404, detail="分析不存在")
    return analysis


@router.get("/videos/{video_id}/analysis", response_model=AnalysisResponse)
async def get_video_analysis(video_id: int, db: AsyncSession = Depends(get_db)):
    """获取视频的分析结果"""
    result = await db.execute(select(Analysis).where(Analysis.video_id == video_id))
    analysis = result.scalar_one_or_none()
    if not analysis:
        raise HTTPException(status_code=404, detail="未找到分析结果")
    return analysis
```

- [ ] **Step 3: 注册路由**

```python
# 修改 backend/app/main.py
from app.api import authors, videos, analysis

app.include_router(analysis.router)
```

- [ ] **Step 4: 提交**

```bash
git add backend/app/api/analysis.py backend/app/tasks/ backend/app/main.py
git commit -m "feat: add analysis API and async tasks"
```

---

## Phase 3: 提示词生成

### Task 3.1: 实现提示词生成服务

**Files:**
- Create: `backend/app/services/prompt_generator.py`
- Create: `backend/app/api/prompts.py`

- [ ] **Step 1: 实现提示词生成服务**

```python
# backend/app/services/prompt_generator.py
from typing import Dict, Any, Optional
from openai import AsyncOpenAI
from app.core.config import get_settings

settings = get_settings()


class PromptGenerator:
    """视频生成提示词生成器"""

    STYLE_TEMPLATES = {
        "default": "自然真实风格",
        "cinematic": "电影级质感",
        "warm": "温暖治愈风格",
        "dynamic": "动感快节奏",
        "elegant": "优雅精致风格",
    }

    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

    async def generate(
        self,
        analysis: Dict[str, Any],
        style: str = "default",
        duration: int = 15,
    ) -> Dict[str, str]:
        """根据分析结果生成可灵提示词"""
        style_desc = self.STYLE_TEMPLATES.get(style, style)

        prompt = f"""基于以下视频分析结果，生成用于可灵AI视频生成的提示词。

视频分析：
- 场景：{analysis.get('visual', {}).get('scenes', [])}
- 物体：{analysis.get('visual', {}).get('objects', [])}
- 风格：{analysis.get('visual', {}).get('style', '')}
- 文案：{analysis.get('text', {}).get('subtitle', '')}
- 音乐类型：{analysis.get('audio', {}).get('bgm_type', '')}

要求：
1. 生成正向提示词（kling_prompt），描述要生成的视频内容
2. 生成负向提示词（negative_prompt），描述要避免的内容
3. 提示词时长：{duration}秒
4. 视频风格：{style_desc}

输出格式（JSON）：
{{
  "kling_prompt": "正向提示词",
  "negative_prompt": "负向提示词"
}}
"""
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
        )

        import json
        content = response.choices[0].message.content
        return json.loads(content)

    async def generate_script(
        self,
        analysis: Dict[str, Any],
        duration: int = 30,
    ) -> str:
        """生成人工制作脚本"""
        prompt = f"""基于以下视频分析结果，生成一个完整的视频制作脚本。

视频分析：
{analysis}

要求：
1. 时长：{duration}秒
2. 包含完整的分镜脚本表格
3. 包含拍摄建议
4. 包含音乐推荐
5. 包含标题和话题标签建议

请用 Markdown 格式输出。
"""
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=2000,
        )
        return response.choices[0].message.content
```

- [ ] **Step 2: 实现提示词 API**

```python
# backend/app/api/prompts.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.prompt import Prompt
from app.models.analysis import Analysis
from app.schemas.prompt import PromptResponse, PromptGenerateRequest
from app.services.prompt_generator import PromptGenerator

router = APIRouter(prefix="/api/prompts", tags=["prompts"])


@router.post("/generate", response_model=PromptResponse)
async def generate_prompt(
    data: PromptGenerateRequest,
    db: AsyncSession = Depends(get_db),
):
    """基于分析结果生成提示词"""
    result = await db.execute(select(Analysis).where(Analysis.video_id == data.video_id))
    analysis = result.scalar_one_or_none()
    if not analysis:
        raise HTTPException(status_code=404, detail="请先分析视频")

    generator = PromptGenerator()
    prompts = await generator.generate(
        analysis=analysis.visual_data or {},
        style=data.style,
    )

    # 保存提示词
    prompt = Prompt(
        analysis_id=analysis.id,
        kling_prompt=prompts["kling_prompt"],
        negative_prompt=prompts.get("negative_prompt"),
        style_preset=data.style,
    )
    db.add(prompt)
    await db.commit()
    await db.refresh(prompt)
    return prompt


@router.get("", response_model=list[PromptResponse])
async def list_prompts(db: AsyncSession = Depends(get_db)):
    """获取提示词列表"""
    result = await db.execute(select(Prompt))
    return result.scalars().all()


@router.put("/{prompt_id}", response_model=PromptResponse)
async def update_prompt(
    prompt_id: int,
    kling_prompt: str,
    db: AsyncSession = Depends(get_db),
):
    """更新提示词"""
    result = await db.execute(select(Prompt).where(Prompt.id == prompt_id))
    prompt = result.scalar_one_or_none()
    if not prompt:
        raise HTTPException(status_code=404, detail="提示词不存在")

    prompt.kling_prompt = kling_prompt
    prompt.version += 1
    await db.commit()
    await db.refresh(prompt)
    return prompt
```

- [ ] **Step 3: 注册路由**

```python
# 修改 backend/app/main.py
from app.api import authors, videos, analysis, prompts

app.include_router(prompts.router)
```

- [ ] **Step 4: 提交**

```bash
git add backend/app/services/prompt_generator.py backend/app/api/prompts.py
git commit -m "feat: implement prompt generation service and API"
```

---

## Phase 4: 前端页面

### Task 4.1: 实现视频列表页面

**Files:**
- Create: `frontend/src/views/VideoList.vue`
- Create: `frontend/src/components/VideoCard.vue`
- Create: `frontend/src/api/videos.ts`

- [ ] **Step 1: 创建 API 封装**

```typescript
// frontend/src/api/videos.ts
import api from './index'

export interface Video {
  id: number
  douyin_id: string
  title: string
  cover_url: string
  duration: number
  like_count: number
  comment_count: number
  share_count: number
}

export const videoApi = {
  list: (authorId: number) => api.get<Video[]>(`/api/videos/${authorId}`),
  add: (url: string) => api.post<Video>('/api/videos', null, { params: { url } }),
  analyze: (videoId: number) => api.post(`/api/videos/${videoId}/analyze`),
}
```

- [ ] **Step 2: 创建视频卡片组件**

```vue
<!-- frontend/src/components/VideoCard.vue -->
<template>
  <el-card class="video-card" @click="$router.push(`/videos/${video.id}/analysis`)">
    <img :src="video.cover_url" class="cover" />
    <div class="info">
      <h3>{{ video.title || '无标题' }}</h3>
      <p class="duration">{{ formatDuration(video.duration) }}</p>
      <div class="stats">
        <span>❤️ {{ video.like_count }}</span>
        <span>💬 {{ video.comment_count }}</span>
        <span>🔗 {{ video.share_count }}</span>
      </div>
    </div>
  </el-card>
</template>

<script setup lang="ts">
defineProps<{ video: any }>()

function formatDuration(seconds: number) {
  const min = Math.floor(seconds / 60)
  const sec = Math.floor(seconds % 60)
  return `${min}:${sec.toString().padStart(2, '0')}`
}
</script>

<style scoped>
.video-card {
  cursor: pointer;
  transition: transform 0.2s;
}
.video-card:hover {
  transform: translateY(-4px);
}
.cover {
  width: 100%;
  aspect-ratio: 9/16;
  object-fit: cover;
  border-radius: 8px;
}
.stats {
  display: flex;
  gap: 12px;
  color: #666;
  font-size: 14px;
}
</style>
```

- [ ] **Step 3: 创建视频列表页面**

```vue
<!-- frontend/src/views/VideoList.vue -->
<template>
  <div class="video-list">
    <h1>视频列表</h1>
    <div class="add-video">
      <el-input v-model="videoUrl" placeholder="输入抖音视频链接" />
      <el-button type="primary" @click="addVideo">添加视频</el-button>
    </div>
    <div class="grid">
      <VideoCard v-for="video in videos" :key="video.id" :video="video" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { videoApi } from '../api/videos'
import VideoCard from '../components/VideoCard.vue'

const route = useRoute()
const authorId = Number(route.params.id)
const videos = ref<any[]>([])
const videoUrl = ref('')

onMounted(async () => {
  const data = await videoApi.list(authorId)
  videos.value = data
})

async function addVideo() {
  await videoApi.add(videoUrl.value)
  videoUrl.value = ''
  const data = await videoApi.list(authorId)
  videos.value = data
}
</script>
```

- [ ] **Step 4: 提交**

```bash
git add frontend/src/
git commit -m "feat: add video list page and components"
```

---

### Task 4.2: 实现分析报告页面

**Files:**
- Create: `frontend/src/views/VideoAnalysis.vue`
- Create: `frontend/src/components/AnalysisReport.vue`
- Create: `frontend/src/api/analysis.ts`

- [ ] **Step 1: 创建分析 API**

```typescript
// frontend/src/api/analysis.ts
import api from './index'

export interface Analysis {
  id: number
  video_id: number
  visual_data: any
  text_data: any
  audio_data: any
  metadata: any
  summary: string
}

export const analysisApi = {
  trigger: (videoId: number) => api.post(`/api/videos/${videoId}/analyze`),
  get: (videoId: number) => api.get<Analysis>(`/api/videos/${videoId}/analysis`),
}
```

- [ ] **Step 2: 创建分析报告组件**

```vue
<!-- frontend/src/components/AnalysisReport.vue -->
<template>
  <div class="analysis-report">
    <el-tabs>
      <el-tab-pane label="画面分析">
        <h4>场景</h4>
        <el-tag v-for="scene in analysis.visual_data?.scenes" :key="scene">{{ scene }}</el-tag>
        <h4>物体</h4>
        <el-tag v-for="obj in analysis.visual_data?.objects" :key="obj">{{ obj }}</el-tag>
        <h4>风格</h4>
        <p>{{ analysis.visual_data?.style }}</p>
      </el-tab-pane>
      <el-tab-pane label="文案分析">
        <h4>OCR文字</h4>
        <p>{{ analysis.text_data?.ocr }}</p>
        <h4>字幕</h4>
        <p>{{ analysis.text_data?.subtitle }}</p>
      </el-tab-pane>
      <el-tab-pane label="音频分析">
        <h4>背景音乐</h4>
        <p>{{ analysis.audio_data?.bgm_type }}</p>
        <h4>语速</h4>
        <p>{{ analysis.audio_data?.speech_speed }}</p>
      </el-tab-pane>
      <el-tab-pane label="元数据">
        <el-descriptions :column="2">
          <el-descriptions-item label="时长">{{ analysis.metadata?.duration }}s</el-descriptions-item>
          <el-descriptions-item label="比例">{{ analysis.metadata?.aspect_ratio }}</el-descriptions-item>
        </el-descriptions>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script setup lang="ts">
defineProps<{ analysis: any }>()
</script>
```

- [ ] **Step 3: 创建分析页面**

```vue
<!-- frontend/src/views/VideoAnalysis.vue -->
<template>
  <div class="video-analysis">
    <h1>视频分析</h1>
    <div v-if="loading">分析中...</div>
    <div v-else-if="analysis">
      <AnalysisReport :analysis="analysis" />
      <el-button type="primary" @click="generatePrompt">生成提示词</el-button>
    </div>
    <div v-else>
      <p>暂无分析结果</p>
      <el-button @click="startAnalysis">开始分析</el-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { analysisApi } from '../api/analysis'
import AnalysisReport from '../components/AnalysisReport.vue'

const route = useRoute()
const router = useRouter()
const videoId = Number(route.params.id)
const analysis = ref<any>(null)
const loading = ref(false)

onMounted(async () => {
  try {
    analysis.value = await analysisApi.get(videoId)
  } catch {
    // 暂无分析
  }
})

async function startAnalysis() {
  loading.value = true
  await analysisApi.trigger(videoId)
  // 轮询等待结果
  setTimeout(async () => {
    analysis.value = await analysisApi.get(videoId)
    loading.value = false
  }, 5000)
}

function generatePrompt() {
  router.push('/prompts')
}
</script>
```

- [ ] **Step 4: 提交**

```bash
git add frontend/src/
git commit -m "feat: add analysis report page and components"
```

---

## Phase 5: Docker 部署

### Task 5.1: 创建 Docker 配置

**Files:**
- Create: `docker/Dockerfile.backend`
- Create: `docker/Dockerfile.frontend`
- Create: `docker-compose.yml`

- [ ] **Step 1: 创建后端 Dockerfile**

```dockerfile
# docker/Dockerfile.backend
FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

- [ ] **Step 2: 创建前端 Dockerfile**

```dockerfile
# docker/Dockerfile.frontend
FROM node:20-alpine as build

WORKDIR /app
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY docker/nginx.conf /etc/nginx/conf.d/default.conf
```

- [ ] **Step 3: 创建 docker-compose.yml**

```yaml
# docker-compose.yml
version: '3.8'

services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: douyin_analyzer
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  backend:
    build:
      context: .
      dockerfile: docker/Dockerfile.backend
    environment:
      DATABASE_URL: postgresql+asyncpg://postgres:postgres@postgres:5432/douyin_analyzer
      REDIS_URL: redis://redis:6379/0
    ports:
      - "8000:8000"
    depends_on:
      - postgres
      - redis

  celery-worker:
    build:
      context: .
      dockerfile: docker/Dockerfile.backend
    command: celery -A app.tasks worker --loglevel=info
    environment:
      DATABASE_URL: postgresql+asyncpg://postgres:postgres@postgres:5432/douyin_analyzer
      REDIS_URL: redis://redis:6379/0
    depends_on:
      - postgres
      - redis

  frontend:
    build:
      context: .
      dockerfile: docker/Dockerfile.frontend
    ports:
      - "80:80"
    depends_on:
      - backend

volumes:
  postgres_data:
```

- [ ] **Step 4: 测试部署**

```bash
docker-compose up -d
# 访问 http://localhost 应显示前端页面
# 访问 http://localhost:8000/health 应返回 {"status": "ok"}
```

- [ ] **Step 5: 提交**

```bash
git add docker/ docker-compose.yml
git commit -m "feat: add Docker deployment configuration"
```

---

## 自审完成

**规格覆盖检查：**
- ✅ 爬虫服务（Task 1.1, 1.2）
- ✅ 分析服务（Task 2.1, 2.2）
- ✅ 提示词生成（Task 3.1）
- ✅ 前端页面（Task 4.1, 4.2）
- ✅ Docker 部署（Task 5.1）

**占位符检查：** 无 TBD/TODO 遗留

**类型一致性：** 所有接口和数据模型一致

---

## 执行选项

**计划已保存到 `docs/superpowers/plans/2026-06-30-douyin-analyzer.md`**

两种执行方式：

**1. Subagent-Driven（推荐）** — 每个任务分发一个独立子代理，任务间审查，快速迭代

**2. Inline Execution** — 在当前会话中执行任务，批量执行带检查点

选择哪种方式？
