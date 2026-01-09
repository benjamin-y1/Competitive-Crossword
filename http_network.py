import requests
import pickle

class Network:
    def __init__(self):
        self.url = "http://localhost:5555"
        self.player_id = None

    def connect(self):
        r = requests.post(self.url + "/join")
        self.player_id = r.json()["player"]

    def send_state(self, board, bomb_request):
        payload = {
            "player": self.player_id,
            "bomb": bomb_request,
            "board": pickle.dumps(board).hex()
        }
        requests.post(self.url + "/update", json=payload)

    def get_state(self):
        r = requests.post(self.url + "/state", json={
            "player": self.player_id
        })
        data = r.json()

        return (
            data["timer"],
            pickle.loads(bytes.fromhex(data["op_board"])),
            pickle.loads(bytes.fromhex(data["my_status"]))
        )
