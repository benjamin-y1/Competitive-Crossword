import random
import string

class Player_Status:
    def __init__(self):
        self.complete = False
        self.time = 0
        self.frozen = False
        self.bombed = False
        self.bombs = 3
        self.freezes = 3
        self.free = False
        self.free_num = 0 #free_num is amount of free letters to give
        self.stage = 0

    def check_frozen(self, frozen_delay, dt, ice_sound):
        if self.frozen:
            if frozen_delay == 10:
                ice_sound.play()

            frozen_delay -= dt

        if frozen_delay <= 0:
            self.frozen = False
            frozen_delay = 10

        return frozen_delay

    def check_bombed(self, board):
        if not self.bombed:
            return

        explosion = "AAAAAAAAAAAAAAAA*****"

        explosion_list = [random.choice(string.ascii_uppercase) if x == "A" else x for x in explosion]
        random.shuffle(explosion_list)
        explosion = "".join(explosion_list)
        explosions = [explosion[:3], explosion[3:8], explosion[8:13], explosion[13:18], explosion[18:]]

        bomb_i = random.randint(0, board.width - 5)
        bomb_j = random.randint(0, board.height - 5)

        for j in range(3):
            if board.grid_access[bomb_i][bomb_j + j + 1] == "-" and explosions[0][j] != "*":
                board.cells[bomb_i][bomb_j + j + 1].value = explosions[0][j]

            if board.grid_access[bomb_i + 4][bomb_j + j + 1] == "-" and explosions[4][j] != "*":
                board.cells[bomb_i + 4][bomb_j + j + 1].value = explosions[4][j]

        for i in range(3):
            for j in range(5):
                if board.grid_access[bomb_i + i + 1][bomb_j + j] == "-" and explosions[i + 1][j] != "*":
                    board.cells[bomb_i + i + 1][bomb_j + j].value = explosions[i + 1][j]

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
            "frozen": self.frozen,
            "free": self.free,
            "free_num": self.free_num,
            "stage": self.stage,
            "time": self.time
        }

    def load_from_dict_server(self, data):
        self.time = data["time"]
        self.free = data["free"]
        self.free_num = data["free_num"]
        self.stage = data["stage"]

    def load_from_dict_client(self, data):
        self.time = data["time"]

        if data["frozen"] and not self.frozen:
            self.frozen = True

        self.bombed = data["bombed"]
        self.free = data["free"]
        self.free_num = data["free_num"]
        self.stage = data["stage"]

    def temp_check(self, board, across_answers, across_numbering, current_time):
        grid_answers = ["".join(board.cells[fill['row']][fill['col'] + x].value for x in range(fill['len'])) for fill in across_numbering]

        if self.time == 0 and across_answers == grid_answers:
            self.time = current_time

            return True

        return False

    def reset(self):
        self.complete = False
        self.time = 0
        self.frozen = False
        self.bombed = False
        self.bombs = 3
        self.freezes = 3
        self.free = False
        self.free_num = 0
        self.stage = 0