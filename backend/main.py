# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random
import time

app = FastAPI(title="数字大屏API", description="智慧城市数据接口")

# 配置CORS，允许前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源（生产环境需要限制）
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 模拟数据生成函数
def generate_kpi_data():
    return {
        "device_count": random.randint(900, 1100),
        "traffic_flow": random.randint(3000, 5000),
        "area_data": [
            {"name": "高新区", "value": random.randint(200, 500)},
            {"name": "中心区", "value": random.randint(600, 900)},
            {"name": "新城区", "value": random.randint(300, 600)},
            {"name": "开发区", "value": random.randint(100, 400)},
        ]
    }

@app.get("/")
def root():
    return {"message": "智慧城市数字大屏API", "status": "running"}

@app.get("/api/stats")
def get_stats():
    """获取统计数据"""
    return generate_kpi_data()

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "timestamp": time.time()}