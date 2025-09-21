from calendar import c
from dataclasses import asdict
import requests
from data.videoTimeFormatter import VideoTimeFormatter
from data.capPerson import PersonCapture

class CountPersonSender:
    def __init__(self, api_url):
        self.api_url = api_url
    def send_count_person_data(self, nb_objet, heure):
        count_person_data : list = []
        formatted_time_ms = int(heure * 1000)
        person_data = PersonCapture(
            nb_objet=nb_objet,
            heure=str( VideoTimeFormatter.formatted_video_time(formatted_time_ms)),
        )
        count_person_data.append(person_data)
        count_person_dict = [asdict(r) for r in count_person_data]
        payload = {
            "data": count_person_dict
        }
        headers = {'content-Type': 'application/json'}
        try:
            response = requests.post(url=self.api_url, json=payload, headers=headers)
            response.raise_for_status()
            print(f"Sent CountPerson data: {payload}")
            print(f"Successfully sent CountPerson data to API: {response.json()}")
        except requests.exceptions.RequestException as e:
            print(f"Error sending CountPerson data to API: {e}")