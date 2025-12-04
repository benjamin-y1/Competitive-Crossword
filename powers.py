from player import Cell

class Player_Status:
    def __init__(self):
        self.complete = False
        self.time = None
        self.frozen = False
        self.bombed = False
        self.bomb_coord = [0, 0, 0, 0] #x1, y1, x2, y2

    def check_frozen(self):
        if self.frozen:
            print("i am frozen")

    def check_bombed(self, board): #top-left and bottom-right rectangle coordinates, inclusive
        if self.bombed:
            x1, y1, x2, y2 = self.bomb_coord

            for i in range(x1, x2 + 1):
                for j in range(y1, y2 + 1):
                    if board.grid_access[i][j] == "-":
                        board.cells[i][j].value = "X"

class Status_Request:
    def __init__(self):
        self.bomb = False
        self.fromzen = False

    def request(self, x):
        if x == "bomb":
            self.bomb = True