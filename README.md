# Photo Tool

一个功能强大的照片处理工具，支持 RAW 格式解码、图像处理、质量检测和元数据读取。

## 功能特性

- 📸 **RAW 解码**: 支持多种 RAW 格式（使用 rawpy）
- 🎨 **图像处理**: 添加白框、文字水印等功能（使用 Pillow）
- 🔍 **图像质量检测**: 自动检测图像质量（使用 opencv-python）
- 📋 **元数据读取**: 读取 EXIF 等图像元数据（使用 exifread）
- 🌐 **Web UI**: 现代化的 Angular 前端界面

## 技术栈

### 后端
- Python 3.8+
- FastAPI
- rawpy - RAW 格式解码
- Pillow - 图像处理
- opencv-python - 图像质量检测
- exifread - 元数据读取

### 前端
- Angular
- TypeScript

## 安装

### 后端

```bash
cd backend
pip install -r requirements.txt
```

### 前端

```bash
cd frontend
npm install
```

## 运行

### 后端

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

或者使用启动脚本：
```bash
./backend/start.sh
```

### 前端

```bash
cd frontend
npm install
ng serve
```

或者使用启动脚本：
```bash
./frontend/start.sh
```

访问 http://localhost:4200

## 项目结构

```
photo-tool/
├── backend/              # Python FastAPI 后端
│   ├── main.py          # 主应用文件
│   ├── services/        # 业务逻辑服务
│   │   ├── raw_decoder.py      # RAW 解码服务
│   │   ├── image_processor.py  # 图像处理服务
│   │   ├── quality_detector.py  # 质量检测服务
│   │   └── metadata_reader.py  # 元数据读取服务
│   ├── requirements.txt # Python 依赖
│   ├── uploads/         # 上传文件目录（自动创建）
│   └── processed/       # 处理结果目录（自动创建）
├── frontend/            # Angular 前端
│   ├── src/
│   │   └── app/         # Angular 应用
│   ├── package.json     # Node.js 依赖
│   └── angular.json     # Angular 配置
├── README.md            # 项目说明
├── LICENSE              # MIT 许可证
└── .gitignore           # Git 忽略文件
```

## API 文档

启动后端后，访问 http://localhost:8000/docs 查看 Swagger API 文档。

## 部署

### GitHub Pages（前端）

项目已配置 GitHub Actions 自动部署前端到 GitHub Pages。

1. 推送代码到 GitHub
2. 在仓库 Settings → Pages 中启用 GitHub Actions
3. 每次推送到 `main` 分支会自动部署

详细部署说明请查看 [DEPLOYMENT.md](DEPLOYMENT.md)

### 后端部署

后端需要单独部署到支持 Python 的平台（Railway、Render、Heroku 等）。

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

详细贡献指南请查看 [CONTRIBUTING.md](CONTRIBUTING.md)

