# 快速推送指南

## ✅ 已完成

- ✅ Git 仓库已初始化
- ✅ 所有代码已提交（2 个提交）
- ✅ 远程仓库已配置：`https://github.com/wen-00/photo-tool.git`
- ✅ 主分支已设置为 `main`

## 🚀 现在只需要推送

运行以下命令：

```bash
cd /Users/songwen/Desktop/photo-tool
git push -u origin main
```

## ⚠️ 如果遇到认证问题

如果提示 `Permission denied` 或需要认证，请使用以下方法之一：

### 方法 1: 使用 Personal Access Token（推荐）

1. **生成 Token**
   - 访问：https://github.com/settings/tokens
   - 点击 "Generate new token (classic)"
   - 勾选 `repo` 权限
   - 生成并复制 token

2. **推送时输入**
   ```bash
   git push -u origin main
   ```
   - 用户名：`wen-00`
   - 密码：**粘贴你的 token**（不是 GitHub 密码）

### 方法 2: 使用脚本

运行我创建的辅助脚本：

```bash
./push_with_token.sh
```

脚本会引导你完成推送。

### 方法 3: 在 URL 中直接使用 Token（一次性）

```bash
# 将 YOUR_TOKEN 替换为你的实际 token
git remote set-url origin https://YOUR_TOKEN@github.com/wen-00/photo-tool.git
git push -u origin main
```

## 📝 推送成功后

1. **验证代码已上传**
   - 访问：https://github.com/wen-00/photo-tool
   - 应该能看到所有代码文件

2. **启用 GitHub Pages**
   - 访问：https://github.com/wen-00/photo-tool/settings/pages
   - Source 选择 "GitHub Actions"
   - 保存

3. **等待自动部署**
   - 查看 Actions：https://github.com/wen-00/photo-tool/actions
   - 等待 "Deploy to GitHub Pages" 完成
   - 访问：https://wen-00.github.io/photo-tool/

## 🆘 需要帮助？

如果遇到问题，查看：
- [FIX_AUTH.md](FIX_AUTH.md) - 详细的认证问题解决方案

