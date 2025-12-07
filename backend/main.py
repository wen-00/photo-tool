from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
import os
from pathlib import Path
from typing import Optional, List
import zipfile
import io

from services.raw_decoder import RawDecoder
from services.image_processor import ImageProcessor
from services.quality_detector import QualityDetector
from services.metadata_reader import MetadataReader

app = FastAPI(title="Photo Tool API", version="1.0.0")

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "http://127.0.0.1:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 创建必要的目录
UPLOAD_DIR = Path("uploads")
PROCESSED_DIR = Path("processed")
UPLOAD_DIR.mkdir(exist_ok=True)
PROCESSED_DIR.mkdir(exist_ok=True)

# 初始化服务
raw_decoder = RawDecoder()
image_processor = ImageProcessor()
quality_detector = QualityDetector()
metadata_reader = MetadataReader()


@app.get("/")
async def root():
    return {"message": "Photo Tool API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    """上传文件"""
    try:
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        return {
            "filename": file.filename,
            "size": len(content),
            "path": str(file_path)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/raw/decode")
async def decode_raw(file: UploadFile = File(...)):
    """解码 RAW 格式图像"""
    try:
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        output_path = raw_decoder.decode(str(file_path))
        return FileResponse(
            output_path,
            media_type="image/jpeg",
            filename=Path(output_path).name
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/image/process")
async def process_image(
    file: UploadFile = File(...),
    add_frame: str = Form("false"),
    frame_width: str = Form("50"),
    frame_color: str = Form("white"),
    text: Optional[str] = Form(None),
    text_position: str = Form("bottom-right"),
    text_color: str = Form("black"),
    add_metadata_border: str = Form("false"),
    metadata_border_color: str = Form("white"),
    metadata_text_color: str = Form("black")
):
    """处理图像（添加边框/文字/元数据边框）"""
    try:
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # 转换字符串为布尔值
        add_frame_bool = add_frame.lower() in ("true", "1", "yes")
        frame_width_int = int(frame_width)
        add_metadata_border_bool = add_metadata_border.lower() in ("true", "1", "yes")
        
        output_path = image_processor.process(
            str(file_path),
            add_frame=add_frame_bool,
            frame_width=frame_width_int,
            frame_color=frame_color,
            text=text,
            text_position=text_position,
            text_color=text_color,
            add_metadata_border=add_metadata_border_bool,
            metadata_border_color=metadata_border_color,
            metadata_text_color=metadata_text_color
        )
        
        return FileResponse(
            output_path,
            media_type="image/jpeg",
            filename=Path(output_path).name
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/image/process/batch")
async def process_images_batch(
    files: List[UploadFile] = File(...),
    add_frame: str = Form("false"),
    frame_width: str = Form("50"),
    frame_color: str = Form("white"),
    text: Optional[str] = Form(None),
    text_position: str = Form("bottom-right"),
    text_color: str = Form("black"),
    add_metadata_border: str = Form("false"),
    metadata_border_color: str = Form("white"),
    metadata_text_color: str = Form("black")
):
    """批量处理图像"""
    try:
        # 转换字符串为布尔值
        add_frame_bool = add_frame.lower() in ("true", "1", "yes")
        frame_width_int = int(frame_width)
        add_metadata_border_bool = add_metadata_border.lower() in ("true", "1", "yes")
        
        processed_files = []
        errors = []
        
        for file in files:
            try:
                # 保存上传的文件
                file_path = UPLOAD_DIR / file.filename
                with open(file_path, "wb") as f:
                    content = await file.read()
                    f.write(content)
                
                # 处理图像
                output_path = image_processor.process(
                    str(file_path),
                    add_frame=add_frame_bool,
                    frame_width=frame_width_int,
                    frame_color=frame_color,
                    text=text,
                    text_position=text_position,
                    text_color=text_color,
                    add_metadata_border=add_metadata_border_bool,
                    metadata_border_color=metadata_border_color,
                    metadata_text_color=metadata_text_color
                )
                
                processed_files.append({
                    "original": file.filename,
                    "processed": Path(output_path).name,
                    "path": output_path
                })
            except Exception as e:
                errors.append({
                    "filename": file.filename,
                    "error": str(e)
                })
        
        # 如果只有一个文件，直接返回文件
        if len(processed_files) == 1 and len(errors) == 0:
            return FileResponse(
                processed_files[0]["path"],
                media_type="image/jpeg",
                filename=processed_files[0]["processed"]
            )
        
        # 多个文件，创建 ZIP 文件
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for item in processed_files:
                zip_file.write(item["path"], item["processed"])
        
        zip_buffer.seek(0)
        
        return FileResponse(
            zip_buffer,
            media_type="application/zip",
            filename="processed_images.zip",
            headers={
                "X-Processed-Count": str(len(processed_files)),
                "X-Error-Count": str(len(errors))
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/image/quality")
async def detect_quality(file: UploadFile = File(...)):
    """检测图像质量"""
    try:
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        quality_info = quality_detector.detect(str(file_path))
        return JSONResponse(content=quality_info)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/metadata/read")
async def read_metadata(file: UploadFile = File(...)):
    """读取图像元数据"""
    try:
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        metadata = metadata_reader.read(str(file_path))
        return JSONResponse(content=metadata)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

