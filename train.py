from ultralytics import YOLO

# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")

# Train
model.train(
    data="data.yaml",
    epochs=5,
    imgsz=640,
    batch=8,
    device="cpu"
)

# Save best model automatically
print("Training Completed")