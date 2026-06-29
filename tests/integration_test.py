import pytest
from fastapi.testclient import TestClient
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import app

client = TestClient(app)

TEST_IMAGE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "images", "images.jpg")
TEST_PYTHON_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "hello_world.py")


def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "人脸检测服务" in response.text
    print("✅ 首页测试通过")


def test_test_endpoint():
    response = client.get("/test")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Face Detection API!"}
    print("✅ /test 接口测试通过")


def test_image_upload_detect():
    with open(TEST_IMAGE_PATH, "rb") as f:
        response = client.post("/detect", files={"file": ("images.jpg", f, "image/jpeg")})
    
    assert response.status_code == 200
    result = response.json()
    assert "faces" in result
    assert "count" in result
    assert isinstance(result["faces"], list)
    assert isinstance(result["count"], int)
    print(f"✅ 图片上传检测通过，检测到 {result['count']} 张人脸")


def test_image_upload_detect_image():
    with open(TEST_IMAGE_PATH, "rb") as f:
        response = client.post("/detect_image", files={"file": ("images.jpg", f, "image/jpeg")})
    
    assert response.status_code == 200
    assert response.headers["content-type"] == "image/jpeg"
    assert len(response.content) > 0
    print("✅ 图片上传返回检测图片通过")


def test_non_image_upload_error():
    with open(TEST_PYTHON_FILE_PATH, "rb") as f:
        response = client.post("/detect", files={"file": ("hello_world.py", f, "text/python")})
    
    assert response.status_code == 400
    print("✅ 非图片文件上传异常处理通过")


def test_non_image_upload_detect_image_error():
    with open(TEST_PYTHON_FILE_PATH, "rb") as f:
        response = client.post("/detect_image", files={"file": ("hello_world.py", f, "text/python")})
    
    assert response.status_code == 400
    print("✅ 非图片文件上传检测图片异常处理通过")


if __name__ == "__main__":
    test_home_page()
    test_test_endpoint()
    test_image_upload_detect()
    test_image_upload_detect_image()
    test_non_image_upload_error()
    test_non_image_upload_detect_image_error()
    print("\n🎉 所有集成测试通过！")