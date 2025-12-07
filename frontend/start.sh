#!/bin/bash

# 启动前端服务
echo "启动 Photo Tool 前端服务..."
echo "确保已安装依赖: npm install"
echo ""

cd "$(dirname "$0")"
ng serve --open

