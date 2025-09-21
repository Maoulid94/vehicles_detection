from dataclasses import dataclass

@dataclass
class InfoRoute:
    id_type: int
    id_route: int
    vitesse_min: str
    vitesse_max: str
    cpt: int
