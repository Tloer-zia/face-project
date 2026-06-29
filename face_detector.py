import cv2
import numpy as np


class FaceDetector:
    def __init__(self, cascade_name: str = 'haarcascade_frontalface_default.xml'):
        self.cascade_path = "models/" + cascade_name
        self.cascade = cv2.CascadeClassifier(self.cascade_path)
        if self.cascade.empty():
            raise ValueError(f"无法加载分类器: {self.cascade_path}")

    def detect_faces(self, image: np.ndarray) -> list:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        return faces

    def detect_and_draw(self, image: np.ndarray, color: tuple = (0, 255, 0), thickness: int = 2) -> np.ndarray:
        faces = self.detect_faces(image)
        result = image.copy()
        for (x, y, w, h) in faces:
            cv2.rectangle(result, (x, y), (x + w, y + h), color, thickness)
        return result