from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import os
from services.metadata_reader import MetadataReader


class ImageProcessor:
    """图像处理器"""
    
    def __init__(self):
        self.output_dir = Path("processed")
        self.output_dir.mkdir(exist_ok=True)
        self.metadata_reader = MetadataReader()
    
    def process(
        self,
        image_path: str,
        add_frame: bool = False,
        frame_width: int = 50,
        frame_color: str = "white",
        text: str = None,
        text_position: str = "bottom-right",
        text_color: str = "black",
        add_metadata_border: bool = False,
        metadata_border_color: str = "white",
        metadata_text_color: str = "black"
    ) -> str:
        """
        处理图像：添加边框和/或文字
        
        Args:
            image_path: 输入图像路径
            add_frame: 是否添加边框（四周）
            frame_width: 边框宽度（像素）
            frame_color: 边框颜色 ("white", "black", "gray" 或十六进制颜色码)
            text: 要添加的文字
            text_position: 文字位置 ("top-left", "top-right", "bottom-left", "bottom-right")
            text_color: 文字颜色 ("white", "black" 或十六进制颜色码)
            add_metadata_border: 是否在底部添加边框并显示元数据
            metadata_border_color: 元数据边框颜色 ("white", "black", "gray" 或十六进制颜色码)
            metadata_text_color: 元数据文字颜色 ("white", "black" 或十六进制颜色码)
            
        Returns:
            输出图像路径
        """
        try:
            # 打开图像
            img = Image.open(image_path)
            original_mode = img.mode
            
            # 转换为 RGB（如果需要）
            if img.mode != "RGB":
                img = img.convert("RGB")
            
            # 添加底部元数据边框（优先）
            if add_metadata_border:
                img = self._add_metadata_border(img, image_path, metadata_border_color, metadata_text_color)
            # 否则添加四周边框
            elif add_frame:
                img = self._add_frame(img, frame_width, frame_color)
            
            # 添加文字
            if text:
                img = self._add_text(img, text, text_position, text_color)
            
            # 生成输出文件名
            input_file = Path(image_path)
            output_filename = input_file.stem + "_processed.jpg"
            output_path = self.output_dir / output_filename
            
            # 保存图像
            img.save(str(output_path), "JPEG", quality=95)
            
            return str(output_path)
        except Exception as e:
            raise Exception(f"Failed to process image: {str(e)}")
    
    def _get_color(self, color_name: str) -> str:
        """将颜色名称转换为RGB值"""
        color_map = {
            "white": "#FFFFFF",
            "black": "#000000",
            "gray": "#808080",
            "grey": "#808080",
            "red": "#FF0000",
            "green": "#008000",
            "blue": "#0000FF"
        }
        
        color_name_lower = color_name.lower()
        if color_name_lower in color_map:
            return color_map[color_name_lower]
        # 如果是十六进制颜色码，直接返回
        if color_name.startswith("#"):
            return color_name
        # 默认返回白色
        return "#FFFFFF"
    
    def _add_frame(self, img: Image.Image, frame_width: int, frame_color: str = "white") -> Image.Image:
        """添加边框"""
        # 创建新图像，尺寸为原图 + 边框
        new_width = img.width + 2 * frame_width
        new_height = img.height + 2 * frame_width
        
        # 获取颜色
        color = self._get_color(frame_color)
        
        # 创建背景
        framed_img = Image.new("RGB", (new_width, new_height), color)
        
        # 将原图粘贴到中心
        framed_img.paste(img, (frame_width, frame_width))
        
        return framed_img
    
    def _add_text(
        self,
        img: Image.Image,
        text: str,
        position: str = "bottom-right",
        text_color: str = "black"
    ) -> Image.Image:
        """添加文字水印"""
        draw = ImageDraw.Draw(img)
        
        # 尝试使用系统字体
        try:
            # macOS
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
        except:
            try:
                # Linux
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
            except:
                # 使用默认字体
                font = ImageFont.load_default()
        
        # 获取文字尺寸
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # 计算文字位置
        padding = 20
        if position == "top-left":
            x, y = padding, padding
        elif position == "top-right":
            x, y = img.width - text_width - padding, padding
        elif position == "bottom-left":
            x, y = padding, img.height - text_height - padding
        else:  # bottom-right
            x, y = img.width - text_width - padding, img.height - text_height - padding
        
        # 获取文字颜色
        color = self._get_color(text_color)
        
        # 绘制文字
        draw.text((x, y), text, font=font, fill=color)
        
        return img
    
    def _add_metadata_border(
        self, 
        img: Image.Image, 
        image_path: str,
        border_color: str = "white",
        text_color: str = "black"
    ) -> Image.Image:
        """在底部添加边框并显示元数据信息"""
        try:
            # 读取元数据
            metadata = self.metadata_reader.read(image_path)
            
            # 提取相机信息
            camera_model = ""
            focal_length = ""
            iso = ""
            aperture = ""
            shutter_speed = ""
            
            # 从 EXIF 数据中提取信息
            exif_data = metadata.get('exif', {})
            pil_exif = metadata.get('pil_exif', {})
            
            # 相机型号
            make = exif_data.get('Make', '') or exif_data.get('Image Make', '')
            model = exif_data.get('Model', '') or exif_data.get('Image Model', '')
            camera_model = (make + ' ' + model).strip()
            if not camera_model:
                make = pil_exif.get('Make', '')
                model = pil_exif.get('Model', '')
                camera_model = (make + ' ' + model).strip()
            
            # 焦距
            focal_length_raw = (
                exif_data.get('FocalLength', '') or 
                exif_data.get('EXIF FocalLength', '') or
                pil_exif.get('FocalLength', '')
            )
            if focal_length_raw:
                try:
                    # 处理分数格式 "23/1" -> "23mm"
                    if '/' in str(focal_length_raw):
                        parts = str(focal_length_raw).split('/')
                        focal_length = f"{int(float(parts[0]) / float(parts[1]))}mm"
                    else:
                        focal_length = f"{int(float(focal_length_raw))}mm"
                except:
                    focal_length = str(focal_length_raw)
            
            # ISO
            iso_raw = (
                exif_data.get('ISOSpeedRatings', '') or 
                exif_data.get('ISO', '') or 
                exif_data.get('EXIF ISOSpeedRatings', '') or
                pil_exif.get('ISOSpeedRatings', '')
            )
            if iso_raw:
                iso = f"ISO {iso_raw}"
            
            # 光圈
            aperture_raw = (
                exif_data.get('FNumber', '') or 
                exif_data.get('EXIF FNumber', '') or
                pil_exif.get('FNumber', '')
            )
            if aperture_raw:
                try:
                    # 处理分数格式
                    if '/' in str(aperture_raw):
                        parts = str(aperture_raw).split('/')
                        f_value = float(parts[0]) / float(parts[1])
                        aperture = f"f{f_value:.1f}"
                    else:
                        aperture = f"f{float(aperture_raw):.1f}"
                except:
                    aperture = f"f{aperture_raw}"
            
            # 快门速度
            shutter_raw = (
                exif_data.get('ExposureTime', '') or 
                exif_data.get('EXIF ExposureTime', '') or
                pil_exif.get('ExposureTime', '')
            )
            if shutter_raw:
                try:
                    # 处理分数格式 "1/4000" -> "1/4000"
                    if '/' in str(shutter_raw):
                        parts = str(shutter_raw).split('/')
                        shutter_speed = f"1/{parts[1]}"
                    else:
                        shutter_value = float(shutter_raw)
                        if shutter_value < 1:
                            shutter_speed = f"1/{int(1/shutter_value)}"
                        else:
                            shutter_speed = f"{shutter_value}s"
                except:
                    shutter_speed = str(shutter_raw)
            
            # 计算边框高度（根据图像宽度，大约 10-15%）
            border_height = max(120, int(img.width * 0.12))
            
            # 创建新图像，在底部添加边框
            new_width = img.width
            new_height = img.height + border_height
            
            # 获取边框颜色
            bg_color = self._get_color(border_color)
            txt_color = self._get_color(text_color)
            
            # 创建背景
            new_img = Image.new("RGB", (new_width, new_height), bg_color)
            
            # 将原图粘贴到顶部
            new_img.paste(img, (0, 0))
            
            # 绘制元数据文字
            draw = ImageDraw.Draw(new_img)
            
            # 尝试使用等宽字体（更适合显示技术信息）
            try:
                # macOS 等宽字体
                font_large = ImageFont.truetype("/System/Library/Fonts/Supplemental/Courier New Bold.ttf", 32)
                font_small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Courier New.ttf", 24)
            except:
                try:
                    # Linux 等宽字体
                    font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 32)
                    font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 24)
                except:
                    try:
                        # 尝试使用系统默认字体
                        font_large = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 32)
                        font_small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                    except:
                        font_large = ImageFont.load_default()
                        font_small = ImageFont.load_default()
            
            # 构建第一行文本（相机型号 + 焦距）
            line1_parts = []
            if camera_model:
                line1_parts.append(camera_model)
            if focal_length:
                line1_parts.append(focal_length)
            if shutter_speed:
                # 将快门速度添加到第一行末尾
                line1_parts.append(shutter_speed.replace('1/', ''))
            line1 = ' '.join(line1_parts)
            
            # 构建第二行文本（焦距 ISO 光圈 快门）
            line2_parts = []
            if focal_length:
                line2_parts.append(focal_length)
            if iso:
                line2_parts.append(iso)
            if aperture:
                line2_parts.append(aperture)
            if shutter_speed:
                line2_parts.append(f"f/{shutter_speed.replace('1/', '')}")
            line2 = ' '.join(line2_parts)
            
            # 计算文字位置（居中）
            y_start = img.height + (border_height - 60) // 2
            
            # 绘制第一行
            if line1:
                bbox1 = draw.textbbox((0, 0), line1, font=font_large)
                text1_width = bbox1[2] - bbox1[0]
                x1 = (new_width - text1_width) // 2
                draw.text((x1, y_start), line1, font=font_large, fill=txt_color)
            
            # 绘制第二行
            if line2:
                bbox2 = draw.textbbox((0, 0), line2, font=font_small)
                text2_width = bbox2[2] - bbox2[0]
                x2 = (new_width - text2_width) // 2
                draw.text((x2, y_start + 40), line2, font=font_small, fill=txt_color)
            
            return new_img
        except Exception as e:
            # 如果元数据读取失败，只添加边框
            border_height = max(120, int(img.width * 0.12))
            new_width = img.width
            new_height = img.height + border_height
            bg_color = self._get_color(border_color)
            new_img = Image.new("RGB", (new_width, new_height), bg_color)
            new_img.paste(img, (0, 0))
            return new_img

