# speed.py
class SpeedEstimator:
    def __init__(self, coord_a, coord_b, distance_m, fps):
        self.coord_a = coord_a
        self.coord_b = coord_b
        self.distance_m = distance_m
        self.fps = fps

        self.speed_entry_time = {}  # track_id -> (timestamp, entry_cy)
        self.vehicle_speed = {}     # track_id -> speed_kmph

        self.pixels_between_coords = abs(self.coord_b - self.coord_a)
        self.meters_per_pixel = self.distance_m / self.pixels_between_coords if self.pixels_between_coords > 0 else 0

        # Track min and max speed observed per vehicle type (using class_id as key)
        self.min_speeds_by_type = {} # class_id -> min_speed
        self.max_speeds_by_type = {} # class_id -> max_speed

    def update_speed(self, track_id, cy, previous_cy_val, current_frame_number, class_id):
        in_zone_now = min(self.coord_a, self.coord_b) <= cy <= max(self.coord_a, self.coord_b)
        in_zone_before = min(self.coord_a, self.coord_b) <= previous_cy_val <= max(self.coord_a, self.coord_b)
        just_entered_zone = not in_zone_before and in_zone_now
        timestamp = current_frame_number / self.fps

        if just_entered_zone and previous_cy_val < cy: # Assuming movement from coord_a to coord_b
            entry_cy = self.coord_a
            self.speed_entry_time[track_id] = (timestamp, entry_cy)

        speed_kmph = 0.0 # Default speed
        if in_zone_now and track_id in self.speed_entry_time:
            start_time, entry_cy = self.speed_entry_time[track_id]
            time_in_zone = timestamp - start_time

            if time_in_zone > 0:
                distance_px = abs(cy - entry_cy)
                distance_m_traveled = distance_px * self.meters_per_pixel
                speed_mps = distance_m_traveled / time_in_zone
                speed_kmph = speed_mps * 3.6
                self.vehicle_speed[track_id] = speed_kmph

                # Update min/max speed values for this specific class_id
                if class_id not in self.min_speeds_by_type or speed_kmph < self.min_speeds_by_type[class_id]:
                    self.min_speeds_by_type[class_id] = speed_kmph
                if class_id not in self.max_speeds_by_type or speed_kmph > self.max_speeds_by_type[class_id]:
                    self.max_speeds_by_type[class_id] = speed_kmph
            else:
                self.vehicle_speed[track_id] = 0.0
        else:
            # If vehicle leaves the zone or is not tracked, remove from speed_entry_time
            self.speed_entry_time.pop(track_id, None)
            self.vehicle_speed.pop(track_id, None)

        return speed_kmph # Return the current speed for drawing

    def get_min_speed_by_type(self, class_id):
        return self.min_speeds_by_type.get(class_id)

    def get_max_speed_by_type(self, class_id):
        return self.max_speeds_by_type.get(class_id)

    # You might still want overall min/max, but for API, we'll use per-type
    def get_overall_min_speed(self):
       if not self.vehicle_speed:
           return None
       return min(self.vehicle_speed.values())

    def get_overall_max_speed(self):
         if not self.vehicle_speed:
           return None
         return max(self.vehicle_speed.values())