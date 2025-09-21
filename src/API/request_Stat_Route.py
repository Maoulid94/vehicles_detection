from dataclasses import asdict
import time
import requests
from data.capRoute import InfoRoute

class StatRouterSender:
    def __init__(self, api_url, route_id):
        self.api_url = api_url
        self.route_id = route_id
        # Define ID type mapping once in the constructor
        self.id_type_map = {
            2: 1,  # Car -> Voiture
            3: 4,  # Motorcycle -> Moto
            5: 2,  # Bus -> Bus
            7: 3   # Truck -> Camion
            # Extend as needed
        }

    def send_speed_request(self, raw_id_type, id_route, vitesse_min, vitesse_max, cpt):
        # Translate raw_id_type using the mapping
        mapped_id_type = self.id_type_map.get(raw_id_type)
        if mapped_id_type is None:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())}] Unknown vehicle type ID: {raw_id_type}")
            return

        # Create InfoRoute instance
        route_data = InfoRoute(
            id_type=mapped_id_type,
            id_route=id_route,
            vitesse_min=f"{vitesse_min:.1f} km/h",
            vitesse_max=f"{vitesse_max:.1f} km/h",
            cpt=cpt
        )

        # Convert to dictionary
        route_dict = [asdict(route_data)]

        # Send the request
        payload = {"data": route_dict}
        headers = {'Content-Type': 'application/json'}

        try:
            response = requests.post(self.api_url, json=payload, headers=headers)
            response.raise_for_status()
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())}] Successfully sent data to API: {response.json()}")
        except requests.exceptions.RequestException as e:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())}] Error sending data to API: {e}")
