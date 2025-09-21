from API.api_Count_Person import CountPersonSender

class APIPersonManager:
    def __init__(self):
        self.api_url_counts_person = "http://192.168.1.4:9092/api/DataIA/StatBouchon"
        self.counts_person__sender = CountPersonSender(api_url=self.api_url_counts_person)

    def send_count_person(self, nb_objet,heure):
        self.counts_person__sender.send_count_person_data(
            nb_objet=nb_objet,
            heure=heure,
        )