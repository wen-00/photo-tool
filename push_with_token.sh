#!/bin/bash
# 使用 Token 推送代码的脚本

echo "=========================================="
echo "GitHub 代码推送助手"
echo "=========================================="
echo ""
echo "请选择推送方式："
echo "1. 使用 Personal Access Token（推荐）"
echo "2. 使用 SSH 密钥"
echo ""
read -p "请输入选项 (1 或 2): " choice

if [ "$choice" = "1" ]; then
    echo ""
    echo "请按照以下步骤获取 Token："
    echo "1. 访问: https://github.com/settings/tokens"
    echo "2. 点击 'Generate new token (classic)'"
    echo "3. 勾选 'repo' 权限"
    echo "4. 生成并复制 token"
    echo ""
    read -p "请输入你的 GitHub Token: " token
    
    if [ -z "$token" ]; then
        echo "错误: Token 不能为空"
        exit 1
    fi
    
    echo ""
    echo "正在配置远程仓库..."
    git remote set-url origin https://${token}@github.com/wen-00/photo-tool.git
    
    echo "正在推送代码..."
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ 推送成功！"
        echo "访问: https://github.com/wen-00/photo-tool"
    else
        echo ""
        echo "❌ 推送失败，请检查 Token 是否正确"
    fi
    
elif [ "$choice" = "2" ]; then
    echo ""
    echo "检查 SSH 密钥..."
    if [ -f ~/.ssh/id_ed25519.pub ] || [ -f ~/.ssh/id_rsa.pub ]; then
        echo "✅ 发现 SSH 密钥"
        echo ""
        echo "请确保已将公钥添加到 GitHub:"
        echo "1. 访问: https://github.com/settings/keys"
        echo "2. 点击 'New SSH key'"
        echo "3. 复制以下公钥内容："
        echo ""
        if [ -f ~/.ssh/id_ed25519.pub ]; then
            cat ~/.ssh/id_ed25519.pub
        else
            cat ~/.ssh/id_rsa.pub
        fi
        echo ""
        read -p "已添加 SSH 密钥到 GitHub？(y/n): " confirmed
        
        if [ "$confirmed" = "y" ]; then
            git remote set-url origin git@github.com:wen-00/photo-tool.git
            echo "正在推送代码..."
            git push -u origin main
            
            if [ $? -eq 0 ]; then
                echo ""
                echo "✅ 推送成功！"
                echo "访问: https://github.com/wen-00/photo-tool"
            else
                echo ""
                echo "❌ 推送失败，请检查 SSH 配置"
            fi
        fi
    else
        echo "❌ 未找到 SSH 密钥"
        echo "请先运行: ssh-keygen -t ed25519 -C 'your_email@example.com'"
    fi
else
    echo "无效的选项"
    exit 1
fi
