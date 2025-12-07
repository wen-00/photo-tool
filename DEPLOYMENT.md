# 部署指南

## GitHub Pages 部署（前端）

本项目使用 GitHub Actions 自动部署前端到 GitHub Pages。

### 前置要求

1. GitHub 账户
2. 已创建 GitHub 仓库

### 部署步骤

1. **在 GitHub 上创建仓库**
   - 访问 https://github.com/new
   - 创建新仓库（例如：`photo-tool`）
   - 不要初始化 README、.gitignore 或 license（我们已经有了）

2. **推送代码到 GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/photo-tool.git
   git push -u origin main
   ```

3. **启用 GitHub Pages**
   - 进入仓库 Settings → Pages
   - Source 选择 "GitHub Actions"
   - 保存设置

4. **自动部署**
   - 每次推送到 `main` 分支时，GitHub Actions 会自动构建并部署
   - 部署完成后，访问：`https://YOUR_USERNAME.github.io/photo-tool/`

### 配置 API 地址

部署到 GitHub Pages 后，需要更新 API 地址指向后端服务。

编辑 `frontend/src/app/app.component.ts`：

```typescript
apiUrl = 'https://your-backend-api.com';  // 替换为实际的后端地址
```

或者使用环境变量（推荐）。

## 后端部署

GitHub Pages 只支持静态网站，后端需要单独部署。推荐方案：

### 方案 1: Railway（推荐）

1. 访问 https://railway.app
2. 使用 GitHub 登录
3. 新建项目 → Deploy from GitHub repo
4. 选择仓库，Railway 会自动检测 Python 项目
5. 设置启动命令：`cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`

### 方案 2: Render

1. 访问 https://render.com
2. 创建新的 Web Service
3. 连接 GitHub 仓库
4. 设置：
   - Build Command: `pip install -r backend/requirements.txt`
   - Start Command: `cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`

### 方案 3: Heroku

1. 安装 Heroku CLI
2. 创建 `Procfile`：
   ```
   web: cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT
   ```
3. 部署：
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### 方案 4: Vercel（需要适配）

Vercel 主要支持 Node.js，Python 需要特殊配置。

## 环境变量配置

后端部署时可能需要配置环境变量：

- `CORS_ORIGINS`: 允许的前端域名（例如：`https://your-username.github.io`）

## 完整部署流程

1. **部署后端**
   - 选择上述任一方案部署后端
   - 获取后端 API 地址（例如：`https://your-api.railway.app`）

2. **更新前端 API 地址**
   - 修改 `frontend/src/app/app.component.ts` 中的 `apiUrl`
   - 提交并推送到 GitHub

3. **前端自动部署**
   - GitHub Actions 会自动构建和部署前端
   - 访问 GitHub Pages 地址即可使用

## 本地开发

```bash
# 后端
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

# 前端
cd frontend
npm install
ng serve
```

## 故障排查

### 前端无法连接后端

- 检查 CORS 配置（`backend/main.py`）
- 确认后端 API 地址正确
- 检查浏览器控制台错误信息

### GitHub Pages 404

- 确认 GitHub Actions 工作流运行成功
- 检查 Pages 设置中的 Source 是否为 "GitHub Actions"
- 查看 Actions 标签页中的错误信息

