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

    def check_bombed(self, board):
        if not self.bombed:
            return

        explosion = "AAAAAAAAAAAAAAAABBBBB" #change to random letters later
        explosion_list = list(explosion)
        random.shuffle(explosion_list)
        explosion = "".join(explosion_list)

        print("💣 YOU ARE BOMBED")

        x1, y1, x2, y2 = self.bomb_coord

        for i in range(x1, x2 + 1):
            for j in range(y1, y2 + 1):
                if board.grid_access[i][j] == "-":
                    board.cells[i][j].value = "X"

        self.bombed = False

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
        return {
            "bombed": self.bombed,
            "bomb_coord": self.bomb_coord,
            "frozen": self.frozen,
            "free": self.free,
            "free_num": self.free_num,
            "stage": self.stage,
            "time": self.time
        }

    def load_from_dict(self, data):
        self.time = data.get("time", self.time)
        self.frozen = data.get("frozen", False)
        self.bombed = data.get("bombed", False)
        self.bomb_coord = data.get("bomb_coord", [0, 0, 0, 0])
        self.free = data.get("free", False)
        self.free_num = data.get("free_num", 0)
        self.stage = data.get("stage", self.stage)

    def temp_check(self, board, across_answers, across_numbering, current_time):
        grid_answers = ["".join(board.cells[fill['row']][fill['col'] + x].value for x in range(fill['len'])) for fill in across_numbering]

        if self.time is None and across_answers == grid_answers:
            self.time = current_time