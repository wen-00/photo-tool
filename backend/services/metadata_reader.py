import exifread
from PIL import Image
from PIL.ExifTags import TAGS
from pathlib import Path
import json
from datetime import datetime


class MetadataReader:
    """元数据读取器"""
    
    def read(self, image_path: str) -> dict:
        """
        读取图像元数据
        
        Args:
            image_path: 图像路径
            
        Returns:
            包含元数据的字典
        """
        try:
            metadata = {}
            
            # 使用 exifread 读取 EXIF 数据
            with open(image_path, 'rb') as f:
                tags = exifread.process_file(f, details=False)
                
                exif_data = {}
                for tag in tags.keys():
                    if tag not in ('JPEGThumbnail', 'TIFFThumbnail', 'Filename', 'EXIF MakerNote'):
                        try:
                            value = str(tags[tag])
                            # 清理标签名
                            clean_tag = tag.replace('EXIF ', '').replace('Image ', '')
                            exif_data[clean_tag] = value
                        except:
                            pass
                
                metadata['exif'] = exif_data
            
            # 使用 PIL 读取更多信息
            try:
                img = Image.open(image_path)
                metadata['basic'] = {
                    'format': img.format,
                    'mode': img.mode,
                    'size': {
                        'width': img.width,
                        'height': img.height
                    }
                }
                
                # 读取 EXIF（如果存在）
                if hasattr(img, '_getexif') and img._getexif() is not None:
                    pil_exif = {}
                    for tag_id, value in img._getexif().items():
                        tag = TAGS.get(tag_id, tag_id)
                        try:
                            # 转换日期时间等特殊类型
                            if isinstance(value, bytes):
                                value = value.decode('utf-8', errors='ignore')
                            elif isinstance(value, tuple):
                                value = str(value)
                            pil_exif[tag] = str(value)
                        except:
                            pass
                    metadata['pil_exif'] = pil_exif
            except Exception as e:
                metadata['pil_error'] = str(e)
            
            # 文件信息
            file_path = Path(image_path)
            metadata['file'] = {
                'filename': file_path.name,
                'size': file_path.stat().st_size,
                'size_mb': round(file_path.stat().st_size / (1024 * 1024), 2),
                'modified': datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
            }
            
            return metadata
        except Exception as e:
            raise Exception(f"Failed to read metadata: {str(e)}")

