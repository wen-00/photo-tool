#!/bin/bash

# 准备部署脚本
# 此脚本用于在部署前准备项目

echo "准备部署..."

# 检查是否在项目根目录
if [ ! -f "README.md" ]; then
    echo "错误: 请在项目根目录运行此脚本"
    exit 1
fi

# 创建必要的目录
mkdir -p .github/workflows
mkdir -p frontend/src/environments

echo "✅ 部署准备完成"
echo ""
echo "下一步："
echo "1. 在 GitHub 上创建新仓库"
echo "2. 运行以下命令推送代码："
echo "   git init"
echo "   git add ."
echo "   git commit -m 'Initial commit'"
echo "   git branch -M main"
echo "   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git"
echo "   git push -u origin main"
echo ""
echo "3. 在 GitHub 仓库 Settings → Pages 中启用 GitHub Actions"

