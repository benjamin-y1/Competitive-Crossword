import socket
import pickle

class Network:

    def __init__(self):
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server = "10.174.28.104"
        self.port = 5556
        self.addr = (self.server, self.port)

    def connect(self):
        try:
            self.client.connect(self.addr)

        except:
            print("connection failed")

    def send_board(self, board):
        try:
            board = pickle.dumps(board)
            print(len(pickle.dumps(board)))
            self.client.sendall(board)

        except:
            print("Couldn't Send Board")

    def receive_board(self):
        try:
            return pickle.loads(self.client.recv(18432))

        except:
            print("Couldn't receive board")