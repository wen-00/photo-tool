import cv2
import numpy as np
from pathlib import Path


class QualityDetector:
    """图像质量检测器"""
    
    def detect(self, image_path: str) -> dict:
        """
        检测图像质量
        
        Args:
            image_path: 图像路径
            
        Returns:
            包含质量信息的字典
        """
        try:
            # 读取图像
            img = cv2.imread(image_path)
            if img is None:
                raise ValueError(f"Failed to read image: {image_path}")
            
            # 转换为灰度图
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # 1. 清晰度检测（拉普拉斯方差）
            laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
            sharpness_score = min(100, (laplacian_var / 500) * 100)  # 归一化到 0-100
            
            # 2. 亮度检测
            brightness = np.mean(gray)
            brightness_score = 100 - abs(brightness - 127) / 127 * 100  # 理想亮度为 127
            
            # 3. 对比度检测
            contrast = gray.std()
            contrast_score = min(100, (contrast / 64) * 100)  # 归一化
            
            # 4. 噪声检测（使用方差）
            noise_level = np.var(gray)
            noise_score = max(0, 100 - (noise_level / 1000) * 100)  # 噪声越低越好
            
            # 5. 分辨率
            height, width = img.shape[:2]
            resolution_score = min(100, ((width * height) / (1920 * 1080)) * 100)
            
            # 综合评分
            overall_score = (
                sharpness_score * 0.3 +
                brightness_score * 0.2 +
                contrast_score * 0.2 +
                noise_score * 0.2 +
                resolution_score * 0.1
            )
            
            # 质量等级
            if overall_score >= 80:
                quality_level = "优秀"
            elif overall_score >= 60:
                quality_level = "良好"
            elif overall_score >= 40:
                quality_level = "一般"
            else:
                quality_level = "较差"
            
            return {
                "overall_score": round(overall_score, 2),
                "quality_level": quality_level,
                "sharpness": round(sharpness_score, 2),
                "brightness": round(brightness_score, 2),
                "contrast": round(contrast_score, 2),
                "noise": round(noise_score, 2),
                "resolution": {
                    "width": width,
                    "height": height,
                    "score": round(resolution_score, 2)
                },
                "details": {
                    "laplacian_variance": round(laplacian_var, 2),
                    "mean_brightness": round(brightness, 2),
                    "contrast_value": round(contrast, 2),
                    "noise_variance": round(noise_level, 2)
                }
            }
        except Exception as e:
            raise Exception(f"Failed to detect image quality: {str(e)}")

