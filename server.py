import os, io
# import cv2
# import numpy as np
from PIL import Image
from fastapi import FastAPI, Request,File, UploadFile
# from ultralytics import YOLO

# model = YOLO("yolo26n.pt")

app = FastAPI()

@app.post("/predict")
def predict(request:Request, file:UploadFile=File(...)):
    content = file.file.read()
    image=Image.open(io.BytesIO(content)).convert("L")
    output="ok haha!"
    # output = model.predict(image)
    return output

@app.get("/")
async def root():
    return {"message": "Hello World"}

# @app.post("/predict")
# async def predict(file: UploadFile = File(...)):
#     contents = await file.read()
#     nparr = np.frombuffer(contents, np.uint8)
#     img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
#     results = model(img)
#
#     # 提取第一个图像的结果（通常 results[0]）
#     result = results[0]
#
#     # 准备可序列化的响应数据
#     detections = []
#     if result.boxes is not None:
#         boxes = result.boxes.xyxy.cpu().numpy()  # 边界框坐标 (x1,y1,x2,y2)
#         confs = result.boxes.conf.cpu().numpy()  # 置信度
#         cls_ids = result.boxes.cls.cpu().numpy()  # 类别ID
#
#         for box, conf, cls_id in zip(boxes, confs, cls_ids):
#             detections.append({
#                 "bbox": box.tolist(),  # 转为 Python list
#                 "confidence": float(conf),
#                 "class_id": int(cls_id),
#                 "class_name": model.names[int(cls_id)]  # 类别名称
#             })
#
#     # 也可以返回原始图像尺寸等元信息
#     response = {
#         "detections": detections,
#         "image_shape": list(img.shape[:2])  # 高,宽
#     }
#     return [response['detections'][0]["class_name"] ,response['detections'][0]["confidence"] ] # 现在可以安全序列化