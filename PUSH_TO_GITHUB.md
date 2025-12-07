# 推送到 GitHub 的完整步骤

## 你的 GitHub 信息

- **用户名**: `wen-00`
- **仓库名**: `photo-tool`
- **仓库地址**: https://github.com/wen-00/photo-tool
- **GitHub Pages URL**: https://wen-00.github.io/photo-tool/

## 步骤 1: 初始化 Git 并推送代码

在项目根目录运行以下命令：

```bash
cd /Users/songwen/Desktop/photo-tool

# 初始化 git（如果还没有）
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit: Photo Tool with batch processing and custom options

- RAW 格式解码（rawpy）
- 图像处理（添加边框、文字水印）
- 图像质量检测（opencv-python）
- 元数据读取（exifread）
- 批量处理功能
- 自定义边框和文字颜色
- Angular 前端 + FastAPI 后端"

# 设置主分支
git branch -M main

# 添加远程仓库
git remote add origin https://github.com/wen-00/photo-tool.git

# 推送代码
git push -u origin main
```

## 步骤 2: 启用 GitHub Pages

1. 访问 https://github.com/wen-00/photo-tool/settings/pages
2. 在 **Source** 下拉菜单中选择 **GitHub Actions**
3. 点击 **Save**

## 步骤 3: 等待自动部署

1. 查看 **Actions** 标签页：https://github.com/wen-00/photo-tool/actions
2. 等待 "Deploy to GitHub Pages" 工作流完成
3. 部署完成后，访问：https://wen-00.github.io/photo-tool/

## 步骤 4: 配置后端 API（重要）

前端部署后，需要更新 API 地址指向后端服务。

### 编辑环境变量文件

编辑 `frontend/src/environments/environment.prod.ts`：

```typescript
export const environment = {
  production: true,
  apiUrl: 'https://your-backend-api.com' // 替换为实际的后端地址
};
```

### 后端部署建议

推荐使用以下平台部署后端：

1. **Railway** (推荐) - https://railway.app
   - 免费额度充足
   - 自动部署
   - 设置启动命令：`cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`

2. **Render** - https://render.com
   - 免费额度有限
   - Build Command: `pip install -r backend/requirements.txt`
   - Start Command: `cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`

3. **Heroku** - https://heroku.com
   - 需要信用卡验证
   - 创建 `Procfile`: `web: cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`

### 更新 CORS 配置

后端部署后，更新 `backend/main.py` 中的 CORS 配置：

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
        "https://wen-00.github.io",  # 添加 GitHub Pages 域名
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 常见问题

### Q: 推送时提示需要认证？
A: 使用 Personal Access Token 或 SSH 密钥。访问 https://github.com/settings/tokens 创建 token。

### Q: GitHub Actions 部署失败？
A: 检查 Actions 日志，常见问题：
- Node.js 版本不匹配
- 构建错误
- 权限问题

### Q: 页面显示 404？
A: 
1. 确认 GitHub Pages 设置中 Source 选择了 "GitHub Actions"
2. 检查 `angular.json` 中的 `baseHref` 是否为 `/photo-tool/`
3. 等待几分钟让 DNS 生效

### Q: 如何更新部署？
A: 只需推送新代码到 `main` 分支：
```bash
git add .
git commit -m "Update: 描述你的更改"
git push
```

## 下一步

1. ✅ 推送代码到 GitHub
2. ✅ 启用 GitHub Pages
3. ⏳ 部署后端 API
4. ⏳ 更新前端 API 地址
5. ⏳ 测试完整功能

祝你部署顺利！🎉

