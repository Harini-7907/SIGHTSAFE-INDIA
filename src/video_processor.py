
import cv2
import pandas as pd
from pathlib import Path
from ultralytics import YOLO
import torch


def process_video(video_path):
    video_path = Path(video_path)

    print("SIGHTSAFE video processing started...")

    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path.resolve()}")

    print("Loading YOLO model...")
    model = YOLO("yolo11n.pt")

    device = 0 if torch.cuda.is_available() else "cpu"
    print("Using device:", device)

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        raise ValueError("Could not open video.")

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    if fps <= 0:
        fps = 25

    Path("outputs/videos").mkdir(parents=True, exist_ok=True)
    Path("outputs/reports").mkdir(parents=True, exist_ok=True)

    output_video = Path("outputs/videos/annotated_road.mp4")
    output_csv = Path("outputs/reports/detections.csv")

    writer = cv2.VideoWriter(
        str(output_video),
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (width, height)
    )

    records = []
    frame_number = 0

    print("Processing video...")

    while True:
        success, frame = cap.read()

        if not success:
            break

        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=[2, 3, 5, 7],
            conf=0.30,
            device=device,
            verbose=False
        )

        result = results[0]
        writer.write(result.plot())

        if result.boxes is not None and len(result.boxes) > 0:
            boxes = result.boxes.xyxy.cpu().numpy()
            confidences = result.boxes.conf.cpu().numpy()
            classes = result.boxes.cls.cpu().numpy().astype(int)

            if result.boxes.id is not None:
                ids = result.boxes.id.cpu().numpy().astype(int)
            else:
                ids = [-1] * len(boxes)

            for box, confidence, cls, track_id in zip(
                boxes, confidences, classes, ids
            ):
                x1, y1, x2, y2 = box

                records.append({
                    "frame": frame_number,
                    "time_seconds": frame_number / fps,
                    "track_id": track_id,
                    "class_id": cls,
                    "class_name": model.names[cls],
                    "confidence": float(confidence),
                    "x1": float(x1),
                    "y1": float(y1),
                    "x2": float(x2),
                    "y2": float(y2)
                })

        frame_number += 1

        if frame_number % 50 == 0:
            print("Frames processed:", frame_number)

    cap.release()
    writer.release()

    pd.DataFrame(records).to_csv(output_csv, index=False)

    print("\nPROCESSING COMPLETE")
    print("Frames:", frame_number)
    print("Detection records:", len(records))
    print("Video:", output_video.resolve())
    print("CSV:", output_csv.resolve())


if __name__ == "__main__":
    process_video("data/raw/road_video.mp4")
