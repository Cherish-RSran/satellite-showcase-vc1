from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import satellites, news, articles, admin, upload
from app.config import settings

app = FastAPI(
    title="遥感卫星展示平台API",
    description="提供卫星数据、新闻和科普文章的API接口",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(satellites.router, prefix="/api/satellites", tags=["satellites"])
app.include_router(news.router, prefix="/api/news", tags=["news"])
app.include_router(articles.router, prefix="/api/articles", tags=["articles"])
app.include_router(admin.router, prefix="/api/admin", tags=["admin"])
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])

@app.get("/")
async def root():
    return {"message": "遥感卫星展示平台API"}