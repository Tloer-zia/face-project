# Face Detection Project

基于 FastAPI 和 OpenCV 的人脸检测项目。

## 项目思路

本项目旨在构建一个简单易用的人脸检测服务，核心思路如下：

1. **后端技术选型**：使用 FastAPI 构建高性能 RESTful API，结合 OpenCV 的 Haar 级联分类器实现轻量级人脸检测
2. **核心功能**：支持图片上传检测和摄像头拍照检测
3. **前后端分离**：前端通过 HTML/CSS/JavaScript 实现交互界面，后端提供检测接口


## 完成情况

| 模块 | 状态 | 说明 |
|------|------|------|
| 项目结构 | ✅ 完成 | 创建完整目录结构 |
| 虚拟环境 | ✅ 完成 | 配置 Python 虚拟环境 |
| 依赖安装 | ✅ 完成 | 安装 FastAPI、OpenCV 等依赖 |
| 人脸检测类 | ✅ 完成 | FaceDetector 封装，使用 Haar 级联分类器 |
| FastAPI 服务 | ✅ 完成 | 三个 API 接口：/、/test、/detect、/detect_image |
| 前端页面 | ✅ 完成 | 图片上传检测功能 |
| 摄像头功能 | ✅ 完成 | 支持开启摄像头、拍照预览、确认检测 |
| 集成测试 | ✅ 完成 | 覆盖首页、测试接口、图片上传、异常处理 |
| 性能测试 | ✅ 完成 | 单次请求时间、并发处理能力测试 |


## 技术栈

- Python 3.14.3
- FastAPI
- OpenCV
- HTML/CSS/JavaScript

## 安装步骤

1. 克隆项目到本地

2. 创建并激活虚拟环境：
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

## 项目结构

```
face-project/
├── app.py                      # FastAPI 应用入口
├── face_detector.py            # 人脸检测核心类
├── requirements.txt            # 依赖列表
├── README.md                   # 项目文档
├── venv/                       # Python 虚拟环境
├── models/                     # DNN 模型文件（备用）
├── static/
│   ├── images/                 # 上传和处理结果图片
│   └── hello_world.py          # 测试用非图片文件
├── templates/
│   └── index.html              # 前端页面
├── logs/
│   └── app.log                 # 访问和错误日志
└── tests/
    ├── test_app.py             # 测试代码（预留）
    ├── integration_test.py     # 集成测试
    └── performance_test.py     # 性能测试
```

## 使用方法

### 构建项目

推荐使用pyenv管理py版本
1. 下载python3.14.3
2. 创建虚拟环境
3. 在虚拟环境中使用`pip install -r requirements.txt`

### 启动服务

``` bash
.\venv\Scripts\python.exe -m app.py
```
服务启动后访问 http://localhost:8000

### 前端功能

1. **上传图片检测**：点击或拖拽图片到上传区域，点击"开始检测"按钮，即可看到带人脸检测框的结果
2. **摄像头拍照检测**：点击"开启摄像头"按钮获取权限，实时预览画面，点击"拍照"按钮捕获照片，查看预览后选择"重拍"或"确认检测"

### API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | / | 首页，返回前端页面 |
| GET | /test | 测试接口，返回欢迎信息 |
| POST | /detect | 上传图片进行人脸检测，返回人脸坐标 JSON |
| POST | /detect_image | 上传图片进行人脸检测，返回带检测框的图片 |

### 接口详细说明

**GET /**
- 返回: HTML 前端页面

**GET /test**
- 返回: `{"message": "Welcome to Face Detection API!"}`

**POST /detect**
- 参数: `file` (图片文件)
- 返回: `{"faces": [{"x": int, "y": int, "width": int, "height": int}, ...], "count": int}`

**POST /detect_image**
- 参数: `file` (图片文件)
- 返回: JPEG 图片流 (带人脸检测框)

### FaceDetector 类方法

- `__init__(cascade_name)`: 初始化分类器，默认使用 haarcascade_frontalface_default.xml
- `detect_faces(image)`: 检测图片中的人脸，返回人脸坐标列表 `[(x, y, w, h), ...]`
- `detect_and_draw(image, color, thickness)`: 检测人脸并绘制检测框，返回处理后的图片

### 测试

#### 集成测试

运行集成测试：
```bash
.\venv\Scripts\python.exe -m pytest tests/integration_test.py -v
```

测试内容：
| 测试用例 | 说明 |
|----------|------|
| `test_home_page` | 测试首页是否正常返回 |
| `test_test_endpoint` | 测试 /test 接口是否正常 |
| `test_image_upload_detect` | 测试图片文件上传检测是否正常 |
| `test_image_upload_detect_image` | 测试图片上传返回检测图片是否正常 |
| `test_non_image_upload_error` | 测试非图片文件上传异常处理 |
| `test_non_image_upload_detect_image_error` | 测试非图片文件上传检测图片异常处理 |

#### 性能测试

运行性能测试（需要先启动服务）：
```bash
.\venv\Scripts\python.exe tests/performance_test.py
```

测试内容：
| 测试项 | 说明 |
|--------|------|
| 单次请求处理时间 | 测试单个图片检测请求的处理耗时 |
| 并发处理能力 | 测试10个并发请求的处理能力和成功率 |

## 日志

访问和错误日志记录在 `logs/app.log` 文件中。

## 注意事项

- 本项目默认使用 OpenCV 内置的 Haar 级联分类器
- `models/` 目录下的 DNN 模型文件为备用方案，如需使用可自行修改代码
- 建议使用正面人脸图片以获得更好的检测效果
- 摄像头功能需使用 HTTPS 协议或 localhost 才能访问（浏览器安全策略限制）
- 摄像头权限需要用户手动点击"开启摄像头"按钮触发（用户手势要求）
- 如果摄像头被拒绝访问，请在浏览器设置中允许摄像头权限
- 如果摄像头被其他应用占用，需先关闭其他应用再尝试

- **2026-06-29 18:12:03** [/]: 访问首页
- **2026-06-29 18:12:13** [/]: 访问首页
- **2026-06-29 18:12:14** [/]: 访问首页