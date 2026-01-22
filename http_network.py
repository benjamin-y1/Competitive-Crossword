import requests

class Network: #all the requests are here for ease of use
    def __init__(self):
        self.url = "http://10.174.161.200:9999"

    def connect(self): #this one just requests a player id
        r = requests.post(self.url + "/join", None)
        try:
            return r.json()
        except Exception as e:
            print("Failed to decode JSON:", r.text)
            raise e

    def get_state(self, data): #this is the main post request used during the game, it requests the state of the opponents board
        r = requests.post(self.url + "/state", json = data)
        try:
            return r.json()
        except Exception as e:
            print("Failed to decode JSON. Server returned:")
            print(r.text)
            raise e

    def bomb_request(self, data): #this requests to bomb the opponent, this one doesn't return any data
        r = requests.post(self.url + "/bomb_request", json = data)

    def ice_request(self, data): #this is one to request to freeze the opponent
        r = requests.post(self.url + "/ice_request", json = data)

    def win_time_request(self, data):
        r = requests.post(self.url + "/win_time_request", json = data)

    def has_the_game_started_yet_question_mark(self, data): #this is the request used during the loading screen, it asks the server to see if the game has started or not and if it has the server will send all the data needed to start the game
        r = requests.post(self.url + "/has_the_game_started_yet_question_mark", json = data)
        try:
            return r.json()
        except Exception as e:
            print("Failed to decode JSON. Server returned:")
            print(r.text)
            raise e

    def end_game(self): #when the game ends the client sends this to the server to tell it that game has ended
        r = requests.post(self.url + "/end_game")