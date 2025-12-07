#!/bin/bash

# 启动后端服务
echo "启动 Photo Tool 后端服务..."
echo "确保已安装依赖: pip install -r requirements.txt"
echo ""

cd "$(dirname "$0")"
uvicorn main:app --reload --host 0.0.0.0 --port 8000

