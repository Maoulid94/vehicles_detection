# vehicle_tracker.py
import base64
import os
import cv2
import cvzone
from speed import SpeedEstimator
from API.request_Stat_Vitesse import StatVitesseSender


class VehicleTracker:
    def __init__(self, coord_a, coord_b, distance_m, counter, fps, names, counting_line_in, counting_line_out,output_dir,stat_vitesse_sender):
        self.counter = counter
        self.counting_line_in = counting_line_in
        self.counting_line_out = counting_line_out
        self.saved_screenshots = set() # Keeps track of track_ids with saved screenshots

        self.speed_estimator = SpeedEstimator(coord_a, coord_b, distance_m, fps)
        self.assigned_sequential_id = {}
        self.next_sequential_id = 1
        self.previous_cy = {}
        self.counted_tracks_in_this_frame = set()
        self.screenshot_log = {}
        self.tracked_objects = {}

        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

        self.stat_vitesse_sender = stat_vitesse_sender

    def update(self, frame, results, names, current_frame_number, cap):
        self.counted_tracks_in_this_frame.clear()
        self.tracked_objects.clear()

        if results[0].boxes.id is not None:
            ids = results[0].boxes.id.cpu().numpy().astype(int)
            boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)
            confs = results[0].boxes.conf.cpu().numpy()
            class_ids = results[0].boxes.cls.int().cpu().tolist()

            for box, track_id, class_id, conf in zip(boxes, ids, class_ids, confs):
                x1, y1, x2, y2 = box
                name = names[class_id]
                cx = (x1 + x2) // 2
                cy = (y1 + y2) // 2

                previous_cy_val = self.previous_cy.get(track_id, cy)
                self.previous_cy[track_id] = cy

                if track_id not in self.assigned_sequential_id:
                    self.assigned_sequential_id[track_id] = self.next_sequential_id
                    self.next_sequential_id += 1

                display_id = self.assigned_sequential_id[track_id]

                # Pass class_id to update_speed
                speed_display = self.speed_estimator.update_speed(track_id, cy,
                                                                  previous_cy_val,
                                                                  current_frame_number,
                                                                  class_id) # Added class_id
                
                if class_id not in self.tracked_objects:
                    self.tracked_objects[class_id] = []
                self.tracked_objects[class_id].append(track_id)

                # --- Counting Logic (both "in" and "out") ---
                if name in self.counter.counts:
                    if previous_cy_val <= self.counting_line_in < cy and track_id not in self.counted_tracks_in_this_frame:
                        self.counter.update(name, 'in')
                        self.counted_tracks_in_this_frame.add(track_id)
                    if previous_cy_val >= self.counting_line_out > cy and track_id not in self.counted_tracks_in_this_frame:
                        self.counter.update(name, 'out')
                        self.counted_tracks_in_this_frame.add(track_id)

                # --- Drawing Annotations ---
                rect_color = (0, 0, 255) if speed_display > 60 else (0, 255, 0)
                cv2.rectangle(frame, (x1, y1), (x2, y2), rect_color, 2)

                cvzone.putTextRect(frame, f'ID:{display_id} {name} {conf:.2f}', (x1, y1 - 10), scale=1, thickness=1,
                                   colorT=(255, 255, 255), colorR=(0, 128, 0), offset=5)

                if speed_display > 0:
                    cvzone.putTextRect(frame, f'Speed:{speed_display:.1f}km/h',
                                       (x1, y2 + 20), scale=1, thickness=1,
                                       colorT=(255, 255, 255), colorR=(0, 128, 120), offset=5)
                # Check if send or not :
                if speed_display > 60:
                    # print(f"Vehicle ID {display_id} exceeding 60 km/h with speed: {speed_display:.1f} km/h")
                    # if track_id not in self.saved_screenshots:
                    #     print(f"  --> Data will be sent for ID {display_id}. Not in saved_screenshots yet.")
                    # else:
                    #     print(f"  --> Data NOT sent for ID {display_id}. Already in saved_screenshots.")
                    if track_id not in self.saved_screenshots:
                        self.saved_screenshots.add(track_id)
                        # 1 Get video Time
                        current_Video_time_ms = cap.get(cv2.CAP_PROP_POS_MSEC)
                        # 2 Prepare image for API (as Base64 bytes)
                        _, buffer = cv2.imencode('.jpg',frame)
                        image_bytes = base64.b64encode(buffer).decode('utf-8')
                        # 3 Send data to StatVitesse API
                        self.stat_vitesse_sender.send_violation_data(video_time_seconds=current_Video_time_ms,
                            vehicle_speed_kmph=speed_display,
                            image_bytes_base64=image_bytes,)

            # Draw Reference Lines
            if False:
                cv2.line(frame, (0, self.coord_a), (frame.shape[1], self.coord_a), (255, 0, 0), 2)
                cv2.line(frame, (0, self.coord_b), (frame.shape[1], self.coord_b), (0, 0, 255), 2)
                cv2.line(frame, (0, self.counting_line_in), (frame.shape[1], self.counting_line_in), (0, 255, 255), 2)
                cv2.line(frame, (0, self.counting_line_out), (frame.shape[1], self.counting_line_out), (0, 255, 0), 2)