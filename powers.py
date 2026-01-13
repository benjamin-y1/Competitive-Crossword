import random

class Player_Status:
    def __init__(self):
        self.complete = False
        self.time = None
        self.frozen = False
        self.bombed = False
        self.free = False
        self.free_num = 0 #free_num is amount of free letters to give
        self.bomb_coord = [0, 0, 0, 0] #x1, y1, x2, y2
        self.stage = 0

    def check_frozen(self):
        if self.frozen:
            print("i am frozen")

    def check_bombed(self, board): #top-left and bottom-right rectangle coordinates, inclusive
        if self.bombed:
            print("you are bombed, you are bombed, you are bombed, you are bombed, you are bombed, you are bombed, you are bombed, you are bombed, you are bombed, you are bombed, you are bombed, you are bombed")
            x1, y1, x2, y2 = self.bomb_coord

            for i in range(x1, x2 + 1):
                for j in range(y1, y2 + 1):
                    if board.grid_access[i][j] == "-":
                        board.cells[i][j].value = "X"

    def check_free(self, width, height, grid_answers, board):
        if self.free:
            for p in range(self.free_num):
                for x in range(100000):
                    a = random.randint(0, height - 1)
                    b = random.randint(0, width - 1)

                    letter = grid_answers[a][b]

                    if board.grid_access[a][b] == "-" and board.cells[a][b].value != letter:
                        board.cells[a][b].value = letter
                        break

            self.free = False

    def load_to_dict(self):
        return {"complete" : self.complete,
                "time" : self.time,
                "frozen" : self.frozen,
                "bombed" : self.bombed,
                "free" : self.free,
                "bomb_coord" : self.bomb_coord}

    def load_from_dict(self, data):
        self.complete = data["complete"]
        self.time = data["time"]
        self.frozen = data["frozen"]
        self.bombed = data["bombed"]
        self.free = data["free"]
        self.bomb_coord = data["bomb_coord"]

    def temp_check(self, board, across_answers, across_numbering, current_time):
        grid_answers = ["".join(board.cells[fill['row']][fill['col'] + x].value for x in range(fill['len'])) for fill in across_numbering]

        if self.time == None and across_answers == grid_answers:
            self.time = current_time