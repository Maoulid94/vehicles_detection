import cv2
import cvzone
from ultralytics import YOLO
from counter import Counter
from utils.config_loader import ConfigLoader
from API.api_manager import APIManager
from frame_processor import FrameProcessor

class VideoProcessor:
    def __init__(self, video_path, config_path="pyproject.toml"):
        self.cap = cv2.VideoCapture(video_path)
        if not self.cap.isOpened():
            raise ValueError(f"Failed to open video file! Please check the video_path: {video_path}")

        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        if self.fps == 0:
            raise ValueError("Failed to get FPS from video file! FPS is 0, which is invalid for speed calculation.")

        self.model = YOLO('yolo12n.pt')
        self.names = self.model.names
        
        config = ConfigLoader.load_config(config_path)
        app_config = config["tool"]["myapp"]

        self.api_manager = APIManager(app_config, self.names)
        self.counter = Counter()

        self.frame_processor = FrameProcessor(
            self.model,
            self.cap,
            self.fps,
            self.names,
            self.counter,
            self.api_manager.stat_vitesse_sender # Pass the sender instance
        )
        
        self.frame_count = 0
        self.last_api_send_time = 0.0

    def process_video(self):
        while True:
            ret, frame = self.cap.read()
            if not ret:
                # Call the APIManager method, passing required data
                # self.api_manager.send_all_tracked_speeds(self.counter, self.frame_processor.vehicle_tracker.speed_estimator)
                break

            self.frame_count += 1
            if self.frame_count % 2 != 0:
                continue

            frame = cv2.resize(frame, (1200, 600))

            processed_frame_data = self.frame_processor.process_frame(frame, self.frame_count)
            frame = processed_frame_data['frame']
            vehicle_detect = processed_frame_data['vehicle_detect']
            overall_min_speed = processed_frame_data['overall_min_speed']
            overall_max_speed = processed_frame_data['overall_max_speed']

            # To call the display method
            # self.counter.display(frame, cvzone, min_speed=overall_min_speed, max_speed=overall_max_speed)

            current_video_time = self.frame_count / self.fps
            if current_video_time - self.last_api_send_time >= 4.95:
                # Call the APIManager method
                self.api_manager.send_all_tracked_speeds(self.counter, self.frame_processor.vehicle_tracker.speed_estimator)
                self.last_api_send_time = current_video_time

            # API sending logic for StatBouchon - only send if condition met
            if vehicle_detect > 11:
                self.api_manager.send_bouchon_data(
                    nb_objet=vehicle_detect,
                    vitesse_min=overall_min_speed,
                    vitesse_max=overall_max_speed,
                    heure=current_video_time,
                    image=frame # Pass the frame directly, encoding will happen in APIManager
                )

            cv2.imshow("Vehicle Tracking", frame)

            if cv2.waitKey(1) & 0xFF == 27:
                break

        self.cap.release()
        cv2.destroyAllWindows()