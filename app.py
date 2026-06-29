from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse, HTMLResponse
from face_detector import FaceDetector
import cv2
import numpy as np
import io
from datetime import datetime

app = FastAPI(title="人脸检测服务", version="1.0.0")

detector = FaceDetector()


def log_access(endpoint: str, details: str):
    log_entry = f"**{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}** [{endpoint}]: {details}\n"
    with open("logs/app.log", "a", encoding="utf-8") as f:
        f.write(log_entry)


@app.get("/")
def index():
    try:
        with open("templates/index.html", "r", encoding="utf-8") as f:
            html_content = f.read()
        log_access("/", "访问首页")
        return HTMLResponse(content=html_content)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>首页文件未找到</h1>", status_code=404)


@app.get("/test")
def test():
    log_access("/test", "测试接口调用成功")
    return {"message": "Welcome to Face Detection API!"}


@app.post("/detect")
def detect_faces(file: UploadFile = File(...)):
    try:
        contents = file.file.read()
        nparr = np.frombuffer(contents, np.uint8)
        try:
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        except Exception:
            image = None
        
        if image is None:
            log_access("/detect", "调用失败: 无法解码图片")
            raise HTTPException(status_code=400, detail="无法解码图片")
        
        faces = detector.detect_faces(image)
        faces_list = [{"x": int(x), "y": int(y), "width": int(w), "height": int(h)} for (x, y, w, h) in faces]
        
        log_access("/detect", f"检测到 {len(faces_list)} 张人脸")
        return {"faces": faces_list, "count": len(faces_list)}
    
    except HTTPException:
        raise
    except Exception as e:
        log_access("/detect", f"调用失败: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/detect_image")
def detect_and_draw_image(file: UploadFile = File(...)):
    try:
        contents = file.file.read()
        nparr = np.frombuffer(contents, np.uint8)
        try:
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        except Exception:
            image = None
        
        if image is None:
            log_access("/detect_image", "调用失败: 无法解码图片")
            raise HTTPException(status_code=400, detail="无法解码图片")
        
        result = detector.detect_and_draw(image)
        
        _, buffer = cv2.imencode(".jpg", result)
        io_buf = io.BytesIO(buffer.tobytes())
        
        faces = detector.detect_faces(image)
        log_access("/detect_image", f"处理图片并返回，检测到 {len(faces)} 张人脸")
        
        return StreamingResponse(io_buf, media_type="image/jpeg")
    
    except HTTPException:
        raise
    except Exception as e:
        log_access("/detect_image", f"调用失败: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)