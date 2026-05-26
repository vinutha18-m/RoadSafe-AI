from ultralytics import YOLO

# load model
model = YOLO("yolov8n.pt")

# test on sample image
results = model("https://ultralytics.com/images/bus.jpg")

# show result
results[0].show()