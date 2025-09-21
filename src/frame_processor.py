from vehicle_tracker import VehicleTracker

class FrameProcessor:
    def __init__(self, model, cap, fps, names, counter, stat_vitesse_sender):
        self.model = model
        self.cap = cap
        self.fps = fps
        self.names = names
        self.counter = counter
        
        self.coord_a = 67
        self.coord_b = 322
        self.distance_m = 50
        self.counting_line_in = 370
        self.counting_line_out = 0 
        self.output_dir = r"D:\Example-Train-video\captures" 

        self.vehicle_tracker = VehicleTracker(
            coord_a=self.coord_a,
            coord_b=self.coord_b,
            distance_m=self.distance_m,
            counter=self.counter,
            fps=self.fps,
            names=self.names,
            counting_line_in=self.counting_line_in,
            counting_line_out=self.counting_line_out,
            output_dir=self.output_dir,
            stat_vitesse_sender=stat_vitesse_sender
        )
    def process_frame(self, frame, current_frame_number):
        # Filter classes to include only car, motorcycle, bus, truck (common COCO classes)
        results = self.model.track(frame, persist=True, classes=[2, 3, 5, 7])
        self.vehicle_tracker.update(frame, results, self.names, current_frame_number, cap=self.cap) 
        vehicle_detect = 0
        if results[0].boxes.id is not None:
            vehicle_detect = len(results[0].boxes.id.cpu().numpy()) #
            print("the Number of Vehicle : ", vehicle_detect)

        overall_min_speed = self.vehicle_tracker.speed_estimator.get_overall_min_speed() #
        overall_max_speed = self.vehicle_tracker.speed_estimator.get_overall_max_speed() #

        return {
            'frame': frame,
            'vehicle_detect': vehicle_detect,
            'overall_min_speed': overall_min_speed,
            'overall_max_speed': overall_max_speed
        }