from player import Cell

class Player_Status:
    def __init__(self):
        self.complete = False
        self.time = None
        self.frozen = False
        self.bombed = False
        self.bomb_coord = [0, 0, 0, 0] #x1, y1, x2, y2

class Power_ups:
    def __init__(self):
        self.bomb = False
        self.frozen = False