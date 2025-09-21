import base64
import cv2
from API.request_Stat_Bouchon import StatBouchonSender
from API.request_Stat_Route import StatRouterSender
from API.request_Stat_Vitesse import StatVitesseSender
# from personDetection.API.api_Count_Person import CountPersonSender

class APIManager:
    def __init__(self, app_config, names):
        self.api_url_stat_route = app_config["API_URL"] + "StatRoute"
        self.api_url_stat_vitesse = app_config["API_URL"] + "StatVitesse"
        self.api_url_stat_bouchon = app_config["API_URL"] + "StatBouchon"

        self.route_id = 2 # Assuming a static route ID
        self.names = names # YOLO names

        self.stat_route_sender = StatRouterSender(self.api_url_stat_route, self.route_id)
        self.stat_vitesse_sender = StatVitesseSender(api_url=self.api_url_stat_vitesse)
        # self.stat_bouchon_sender = StatBouchonSender(api_url=self.api_url_stat_bouchon)

    # Renamed and modified to accept necessary data
    def send_all_tracked_speeds(self, counter, speed_estimator):
        for id_type, mapped_id_type in self.stat_route_sender.id_type_map.items():
            vehicle_type_name = self.names[id_type]
            vitesse_min = speed_estimator.get_min_speed_by_type(id_type)
            vitesse_max = speed_estimator.get_max_speed_by_type(id_type)
            cpt = counter.counts.get(vehicle_type_name, {}).get('in', 0)

            if vitesse_min is not None and vitesse_max is not None:
                self.stat_route_sender.send_speed_request(
                    raw_id_type=id_type,
                    id_route=self.stat_route_sender.route_id,
                    vitesse_min=vitesse_min,
                    vitesse_max=vitesse_max,
                    cpt=cpt
                )

    def send_bouchon_data(self, nb_objet, vitesse_min, vitesse_max, heure, image):
        if image is None or image.size == 0:
            print("Warning: Attempted to encode an empty or invalid frame for bouchon API.")
            return

        ret, buffer = cv2.imencode('.jpg', image)
        if not ret:
            print("Error encoding frame for bouchon API.")
            return
        image_base64 = base64.b64encode(buffer).decode('utf-8')
        print(f"Sending bouchon data: Nbr: {nb_objet}, Min Speed: {vitesse_min:.1f} km/h, Max Speed: {vitesse_max:.1f} km/h, Time: {heure}")
        # self.stat_bouchon_sender.send_bouchon_data(
        #     nb_objet=nb_objet,
        #     vitesse_min=vitesse_min,
        #     vitesse_max=vitesse_max,
        #     heure=heure,
        #     image=image_base64
        # )
   
