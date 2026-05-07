#!/bin/bash

# 启动后端服务
echo "启动后端服务..."
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &

# 等待后端服务启动
sleep 3

# 启动前端服务
echo "启动前端服务..."
cd ../frontend
npm run dev