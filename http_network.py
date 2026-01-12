import requests
import pickle
import json

class Network:
    def __init__(self):
        self.url = "http://192.168.68.60:9999"
        self.player_id = None

    def connect(self):
        r = requests.post(self.url + "/join", None, timeout = 0.5)
        try:
            return r.json()
        except Exception as e:
            print("Failed to decode JSON:", r.text)
            raise e

    def get_state(self, data):
        r = requests.post(self.url + "/state", json = data, timeout = 0.5)
        try:
            return r.json()
        except Exception as e:
            print("Failed to decode JSON. Server returned:")
            print(r.text)
            raise e

    def bomb_request(self, data):
        r = requests.post(self.url + "/bomb_request", json = data, timeout = 0.5)
