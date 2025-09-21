from dataclasses import dataclass

@dataclass
class BouchonCapture:
    nb_objet: int
    vitesse_min: str
    vitesse_max: str
    heure: str
    image: bytes
