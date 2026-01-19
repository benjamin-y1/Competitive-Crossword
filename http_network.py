import requests

class Network:
    def __init__(self):
        self.url = "http://10.174.163.243:9999"

    def connect(self):
        r = requests.post(self.url + "/join", None)
        try:
            return r.json()
        except Exception as e:
            print("Failed to decode JSON:", r.text)
            raise e

    def get_state(self, data):
        r = requests.post(self.url + "/state", json = data)
        try:
            return r.json()
        except Exception as e:
            print("Failed to decode JSON. Server returned:")
            print(r.text)
            raise e

    def bomb_request(self, data):
        r = requests.post(self.url + "/bomb_request", json = data)

    def ice_request(self, data):
        r = requests.post(self.url + "/ice_request", json = data)

    def win_time_request(self, data):
        r = requests.post(self.url + "/win_time_request", json = data)

    def has_the_game_started_yet_question_mark(self, data):
        r = requests.post(self.url + "/has_the_game_started_yet_question_mark", json = data)
        try:
            return r.json()
        except Exception as e:
            print("Failed to decode JSON. Server returned:")
            print(r.text)
            raise e

    def end_game(self):
        r = requests.post(self.url + "/end_game")