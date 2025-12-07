import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { CommonModule } from '@angular/common';
import { HttpClient, HttpEventType } from '@angular/common/http';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, CommonModule, FormsModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent {
  title = 'Photo Tool';
  activeTab = 'upload';
  apiUrl = 'http://localhost:8000';
  
  // 文件上传
  selectedFile: File | null = null;
  selectedFiles: File[] = [];
  previewUrl: string | null = null;
  batchMode = false;
  
  // RAW 解码
  rawDecoding = false;
  decodedImageUrl: string | null = null;
  
  // 图像处理
  addFrame = false;
  frameWidth = 50;
  frameColor = 'white';
  watermarkText = '';
  textPosition = 'bottom-right';
  textColor = 'black';
  addMetadataBorder = false;
  metadataBorderColor = 'white';
  metadataTextColor = 'black';
  processing = false;
  batchProcessing = false;
  processedImageUrl: string | null = null;
  processedZipUrl: string | null = null;
  processedCount = 0;
  errorCount = 0;
  
  // 质量检测
  qualityChecking = false;
  qualityResult: any = null;
  
  // 元数据
  metadataLoading = false;
  metadataResult: any = null;
  
  constructor(private http: HttpClient) {}
  
  onFileSelected(event: any) {
    const files = event.target.files;
    if (files && files.length > 0) {
      if (files.length === 1) {
        // 单文件模式
        this.selectedFile = files[0];
        this.selectedFiles = [files[0]];
        this.batchMode = false;
        // 创建预览
        const reader = new FileReader();
        reader.onload = (e: any) => {
          this.previewUrl = e.target.result;
        };
        reader.readAsDataURL(files[0]);
      } else {
        // 批量模式
        this.selectedFiles = Array.from(files);
        this.selectedFile = files[0];
        this.batchMode = true;
        // 预览第一张图片
        const reader = new FileReader();
        reader.onload = (e: any) => {
          this.previewUrl = e.target.result;
        };
        reader.readAsDataURL(files[0]);
      }
    }
  }
  
  toggleBatchMode() {
    this.batchMode = !this.batchMode;
    this.selectedFiles = [];
    this.selectedFile = null;
    this.previewUrl = null;
    this.processedImageUrl = null;
    this.processedZipUrl = null;
  }
  
  switchTab(tab: string) {
    this.activeTab = tab;
    // 重置结果
    this.decodedImageUrl = null;
    this.processedImageUrl = null;
    this.qualityResult = null;
    this.metadataResult = null;
  }
  
  decodeRaw() {
    if (!this.selectedFile) {
      alert('请先选择文件');
      return;
    }
    
    this.rawDecoding = true;
    const formData = new FormData();
    formData.append('file', this.selectedFile);
    
    this.http.post(`${this.apiUrl}/api/raw/decode`, formData, {
      responseType: 'blob'
    }).subscribe({
      next: (blob) => {
        this.decodedImageUrl = URL.createObjectURL(blob);
        this.rawDecoding = false;
      },
      error: (error) => {
        console.error('RAW 解码失败:', error);
        alert('RAW 解码失败: ' + (error.error?.message || error.message));
        this.rawDecoding = false;
      }
    });
  }
  
  processImage() {
    if (this.batchMode) {
      this.processImagesBatch();
      return;
    }
    
    if (!this.selectedFile) {
      alert('请先选择文件');
      return;
    }
    
    this.processing = true;
    const formData = new FormData();
    formData.append('file', this.selectedFile);
    formData.append('add_frame', String(this.addFrame));
    formData.append('frame_width', String(this.frameWidth));
    formData.append('frame_color', this.frameColor);
    formData.append('add_metadata_border', String(this.addMetadataBorder));
    formData.append('metadata_border_color', this.metadataBorderColor);
    formData.append('metadata_text_color', this.metadataTextColor);
    if (this.watermarkText) {
      formData.append('text', this.watermarkText);
      formData.append('text_position', this.textPosition);
      formData.append('text_color', this.textColor);
    }
    
    this.http.post(`${this.apiUrl}/api/image/process`, formData, {
      responseType: 'blob'
    }).subscribe({
      next: (blob) => {
        this.processedImageUrl = URL.createObjectURL(blob);
        this.processing = false;
      },
      error: (error) => {
        console.error('图像处理失败:', error);
        alert('图像处理失败: ' + (error.error?.message || error.message));
        this.processing = false;
      }
    });
  }
  
  processImagesBatch() {
    if (this.selectedFiles.length === 0) {
      alert('请先选择文件');
      return;
    }
    
    this.batchProcessing = true;
    this.processedCount = 0;
    this.errorCount = 0;
    
    const formData = new FormData();
    // 添加所有文件（注意：FastAPI 需要每个文件都使用 'files' 作为 key）
    this.selectedFiles.forEach(file => {
      formData.append('files', file, file.name);
    });
    
    formData.append('add_frame', String(this.addFrame));
    formData.append('frame_width', String(this.frameWidth));
    formData.append('frame_color', this.frameColor);
    formData.append('add_metadata_border', String(this.addMetadataBorder));
    formData.append('metadata_border_color', this.metadataBorderColor);
    formData.append('metadata_text_color', this.metadataTextColor);
    if (this.watermarkText) {
      formData.append('text', this.watermarkText);
      formData.append('text_position', this.textPosition);
      formData.append('text_color', this.textColor);
    }
    
    this.http.post(`${this.apiUrl}/api/image/process/batch`, formData, {
      responseType: 'blob',
      observe: 'response'
    }).subscribe({
      next: (response) => {
        const blob = response.body!;
        const headers = response.headers;
        this.processedCount = parseInt(headers.get('X-Processed-Count') || '0', 10);
        this.errorCount = parseInt(headers.get('X-Error-Count') || '0', 10);
        
        if (this.selectedFiles.length === 1) {
          this.processedImageUrl = URL.createObjectURL(blob);
        } else {
          this.processedZipUrl = URL.createObjectURL(blob);
        }
        this.batchProcessing = false;
      },
      error: (error) => {
        console.error('批量处理失败:', error);
        alert('批量处理失败: ' + (error.error?.message || error.message));
        this.batchProcessing = false;
      }
    });
  }
  
  checkQuality() {
    if (!this.selectedFile) {
      alert('请先选择文件');
      return;
    }
    
    this.qualityChecking = true;
    const formData = new FormData();
    formData.append('file', this.selectedFile);
    
    this.http.post(`${this.apiUrl}/api/image/quality`, formData).subscribe({
      next: (result) => {
        this.qualityResult = result;
        this.qualityChecking = false;
      },
      error: (error) => {
        console.error('质量检测失败:', error);
        alert('质量检测失败: ' + (error.error?.message || error.message));
        this.qualityChecking = false;
      }
    });
  }
  
  readMetadata() {
    if (!this.selectedFile) {
      alert('请先选择文件');
      return;
    }
    
    this.metadataLoading = true;
    const formData = new FormData();
    formData.append('file', this.selectedFile);
    
    this.http.post(`${this.apiUrl}/api/metadata/read`, formData).subscribe({
      next: (result) => {
        this.metadataResult = result;
        this.metadataLoading = false;
      },
      error: (error) => {
        console.error('元数据读取失败:', error);
        alert('元数据读取失败: ' + (error.error?.message || error.message));
        this.metadataLoading = false;
      }
    });
  }
}

