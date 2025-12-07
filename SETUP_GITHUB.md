# GitHub 部署快速指南

## 需要的信息

为了完成部署，我需要以下信息：

1. **GitHub 用户名**（例如：`your-username`）
2. **仓库名称**（例如：`photo-tool`）
3. **是否使用自定义域名**（可选）

## 部署步骤

### 1. 在 GitHub 上创建仓库

访问 https://github.com/new 创建新仓库：
- Repository name: `photo-tool`（或你喜欢的名称）
- Description: `一个功能强大的照片处理工具`
- 选择 Public（公开）或 Private（私有）
- **不要**勾选 "Initialize this repository with a README"（我们已经有了）

### 2. 初始化并推送代码

运行以下命令：

```bash
cd /Users/songwen/Desktop/photo-tool

# 初始化 git
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit: Photo Tool with batch processing and custom options"

# 设置主分支
git branch -M main

# 添加远程仓库（替换 YOUR_USERNAME 和 YOUR_REPO）
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 推送代码
git push -u origin main
```

### 3. 启用 GitHub Pages

1. 进入你的 GitHub 仓库
2. 点击 **Settings** → **Pages**
3. 在 **Source** 下拉菜单中选择 **GitHub Actions**
4. 保存设置

### 4. 等待自动部署

- GitHub Actions 会自动运行构建和部署
- 查看 **Actions** 标签页了解部署进度
- 部署完成后，访问：`https://YOUR_USERNAME.github.io/photo-tool/`

## 配置后端 API 地址

部署后，前端需要连接到后端 API。有两种方式：

### 方式 1: 修改环境变量文件（推荐）

编辑 `frontend/src/environments/environment.prod.ts`：

```typescript
export const environment = {
  production: true,
  apiUrl: 'https://your-backend-api.com' // 替换为实际的后端地址
};
```

### 方式 2: 使用 GitHub Secrets（高级）

1. 在仓库 Settings → Secrets and variables → Actions 中添加 secret
2. 在 GitHub Actions workflow 中使用 secret

## 后端部署建议

由于 GitHub Pages 只支持静态网站，后端需要单独部署。推荐平台：

1. **Railway** - https://railway.app（最简单）
2. **Render** - https://render.com（免费额度）
3. **Heroku** - https://heroku.com（需要信用卡）

详细说明请查看 [DEPLOYMENT.md](DEPLOYMENT.md)

## 常见问题

### Q: 部署后页面显示 404？
A: 检查 GitHub Actions 是否运行成功，确认 Pages 设置中 Source 选择了 "GitHub Actions"

### Q: 如何更新部署？
A: 只需推送代码到 `main` 分支，GitHub Actions 会自动重新部署

### Q: 如何更改仓库名称？
A: 在 GitHub 仓库 Settings → 最下方可以重命名仓库，然后更新 `angular.json` 中的 `baseHref`

## 下一步

部署完成后，记得：
1. 部署后端 API
2. 更新前端环境变量中的 API 地址
3. 测试完整功能

