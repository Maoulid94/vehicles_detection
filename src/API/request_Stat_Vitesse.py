import time
import requests
from data.capVitesse import VitesseCapture 
from data.videoTimeFormatter import VideoTimeFormatter
from dataclasses import asdict

class StatVitesseSender:
    def __init__(self, api_url):
        self.api_url = api_url

    def send_violation_data(self, video_time_seconds, vehicle_speed_kmph, image_bytes_base64):
        lisetvit : list[VitesseCapture] = []

        vitesse_data= VitesseCapture(vitesse=f"{float(vehicle_speed_kmph):.1f} km/h", 
                                     heure=str(VideoTimeFormatter.formatted_video_time(video_time_seconds)),
                                     image=image_bytes_base64)
        lisetvit.append(vitesse_data)
        vit_dict = [asdict(r) for r in lisetvit]
        payload = {
           "data": vit_dict
        }
        headers = {'Content-Type': 'application/json'}
        try:
            response = requests.post(self.api_url, json=payload, headers=headers)
            response.raise_for_status()
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())}] Successfully sent StatVitesse violation data to API: {response.json()}")
        except requests.exceptions.RequestException as e:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())}] Error sending StatVitesse violation data to API: {e}")