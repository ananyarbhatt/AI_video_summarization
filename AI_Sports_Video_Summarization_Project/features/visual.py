from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def extract_visual_features(frame):
    return model(frame)
