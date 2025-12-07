import rawpy
import imageio
from pathlib import Path
import os


class RawDecoder:
    """RAW 格式解码器"""
    
    def __init__(self):
        self.output_dir = Path("processed")
        self.output_dir.mkdir(exist_ok=True)
    
    def decode(self, raw_file_path: str) -> str:
        """
        解码 RAW 文件为 JPEG
        
        Args:
            raw_file_path: RAW 文件路径
            
        Returns:
            输出 JPEG 文件路径
        """
        try:
            raw_file = Path(raw_file_path)
            if not raw_file.exists():
                raise FileNotFoundError(f"RAW file not found: {raw_file_path}")
            
            # 使用 rawpy 读取 RAW 文件
            with rawpy.imread(raw_file_path) as raw:
                # 转换为 RGB 图像
                rgb = raw.postprocess()
            
            # 生成输出文件名
            output_filename = raw_file.stem + "_decoded.jpg"
            output_path = self.output_dir / output_filename
            
            # 保存为 JPEG
            imageio.imsave(str(output_path), rgb, quality=95)
            
            return str(output_path)
        except Exception as e:
            raise Exception(f"Failed to decode RAW file: {str(e)}")

