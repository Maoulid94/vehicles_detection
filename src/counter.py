from matplotlib import scale

class Counter:
    def __init__(self):
        self.counts = {
            'car':{'in': 0, 'out': 0},
            'bus':{'in': 0, 'out': 0},
            'truck':{'in': 0, 'out': 0},
            'motorcycle':{'in': 0, 'out': 0}
        }
    def update(self, vehicle_type, direction):
        if vehicle_type in self.counts and direction in ['in', 'out']:
            self.counts[vehicle_type][direction] += 1
    def get_counts(self):
        return self.counts
    def display(self, frame, cvzone, min_speed=None,max_speed=None):
        # display the total of in and out 
        voie_A = self.counts["car"]["in"]
        total_car = self.counts["car"]["in"]
        total_moto = self.counts["motorcycle"]["in"]
        total_bus = self.counts["bus"]["in"]
        total_truck = self.counts["truck"]["in"]
        cvzone.putTextRect(frame, f'Car: {total_car}', (60, 40), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(0, 128, 0))
        cvzone.putTextRect(frame, f'Moto: {total_moto}', (640, 40), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(0, 0, 120))
        cvzone.putTextRect(frame, f'Bus: {total_bus}', (60, 90), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(0, 128, 0))
        cvzone.putTextRect(frame, f'Truck: {total_truck}', (640, 90), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(0, 0, 120))
        # Display min/max speed if available
        if min_speed is not None:
            cvzone.putTextRect(frame, f"Min Speed: {min_speed:.1f} km/h", (60, 90), scale=1.5, thickness=2, colorT=(255, 255, 255), colorR=(100, 100, 200))
        if max_speed is not None:
            cvzone.putTextRect(frame, f"Max Speed: {max_speed:.1f} km/h", (640, 90), scale=1.5, thickness=2, colorT=(255, 255, 255), colorR=(200, 50, 50))

        # cvzone.putTextRect(frame, f'Car In: {self.counts["car"]["in"]}', (60, 40), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(0, 128, 0))
        # cvzone.putTextRect(frame, f'Car Out: {self.counts["car"]["out"]}', (640, 40), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(0, 0, 120))

        # cvzone.putTextRect(frame, f'Bus In: {self.counts["bus"]["in"]}', (60, 90), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(120, 0, 120))
        # cvzone.putTextRect(frame, f'Bus Out: {self.counts["bus"]["out"]}', (640, 90), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(0, 120, 120))

        # cvzone.putTextRect(frame, f'Truck In: {self.counts["truck"]["in"]}', (60, 140), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(120, 120, 0))
        # cvzone.putTextRect(frame, f'Truck Out: {self.counts["truck"]["out"]}', (640, 140), scale=2, thickness=2, colorT=(255, 255, 255), colorR=(0, 120, 0))
        