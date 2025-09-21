from dataclasses import asdict
# from re import M, S
import time
# from tkinter import Y
import requests
from data.capBouchon import BouchonCapture
from data.videoTimeFormatter import VideoTimeFormatter

class StatBouchonSender:
    def __init__(self,api_url):
        self.api_url = api_url
    def send_bouchon_data(self,nb_objet,vitesse_min,vitesse_max,heure,image):
        bouchonLists : list[BouchonCapture] = []
        
        formatted_time_ms = int(heure * 1000)

        bouchon_data = BouchonCapture(nb_objet=nb_objet,vitesse_min=f"{float(vitesse_min):.1f} km/h",
                                      vitesse_max=f"{float(vitesse_max):.1f} km/h",
                                      heure=str(VideoTimeFormatter.formatted_video_time(formatted_time_ms)),image=image)
        bouchonLists.append(bouchon_data)
        bouchon_dict = [asdict(r)for r in bouchonLists]
        payload = {
            "data":bouchon_dict
        }
        headers = {'content-Type':'application/json'}
        try:
            response = requests.post(url=self.api_url,json=payload,headers=headers)
            response.raise_for_status()
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S',time.localtime())}] Successfully sent Bouchon data to API:{response.json()}")
        except requests.exceptions.RequestException as e:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())}] Error sending StatVitesse violation data to API: {e}")
