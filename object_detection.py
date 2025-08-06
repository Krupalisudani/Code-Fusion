from ultralytics import YOLO
import cv2

model = YOLO('yolov8n.pt')  # lightweight & fast

def detect_objects(frames):
    all_data = []
    for i, frame in enumerate(frames):
        results = model(frame)[0]
        objects = [model.names[int(cls)] for cls in results.boxes.cls]
        all_data.append({
            "frame_index": i,
            "objects": objects
        })
    return all_data
