from logging import config
import time
import cv2
from ultralytics import YOLO
import yt_dlp
from API.api_person_manager import APIPersonManager
# Initialize API manager
api_manager = APIPersonManager()

def get_youtube_stream_url(video_url):
    ydl_opts = {
        'format': 'best',
        'quiet': True, # Suppress output
        'noplaylist': True, # Do not download playlists
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=False)
        return info['url']

# Load YOLO model
model = YOLO("yolo12n.pt")  # Person detection (class 0)

# load the path of the video
video = "person_Video.mp4"
# YouTube Live Video
video_url = "https://youtu.be/uDdYHTtvzrI"
stream_url = get_youtube_stream_url(video_url)
# Use OpenCV to capture the video
cap = cv2.VideoCapture(video)
if not cap.isOpened():
    print("Failed to open video stream")
    exit()
# Set to track unique person IDs
unique_ids = set()
last_send_time = time.time()
while True:
    ret, frame = cap.read()
    if not ret:
        print("Stream ended or interrupted")
        break
    frame = cv2.resize(frame, (1480, 720))
    # Detect only people (class 0)
    results = model.track(frame,persist=True, classes=[0])
    count = 0
    if results and results[0].boxes.id is not None:
            for box in results[0].boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                class_id = int(box.cls[0])
                track_id = int(box.id[0])
                label = model.names[class_id]
                
                unique_ids.add(track_id)
                count += 1
                # Draw bounding box and label
                if conf > 0.5:
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(frame, f" ID:{track_id} {label} {conf:.2f}", (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    cv2.putText(frame, f"Count: {count}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    cv2.putText(frame, f"Total-Persons: {len(unique_ids)}", (1150, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    # Send data to API every 10 seconds
    current_time = time.time()
    if current_time - last_send_time >= 4.95:
        video_time = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000.0
        api_manager.send_count_person(nb_objet=len(unique_ids), heure=video_time)
        last_send_time = current_time

    cv2.imshow("Live Person Detection", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        break

cap.release()
cv2.destroyAllWindows()
