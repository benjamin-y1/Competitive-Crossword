import random
import string

class Player_Status:
    def __init__(self):
        self.complete = False
        self.time = 0 #set to final time if you win or -1 if you lose
        self.frozen = False #are you frozen
        self.bombed = False #have you been bombed
        self.bombs = 3 #how many powerups
        self.freezes = 3
        self.free = False #set to True when new time stage is reached
        self.free_num = 0 #free_num is amount of free letters to give
        self.stage = 0 #current time stage

    def check_frozen(self, frozen_delay, dt, ice_sound):
        if self.frozen:
            if frozen_delay == 10:
                ice_sound.play() #play ice sound once

            frozen_delay -= dt

        if frozen_delay <= 0: #reset freeze status after freeze is done
            self.frozen = False
            frozen_delay = 10

        return frozen_delay

    def check_bombed(self, board, explosion_sound):
        if not self.bombed:
            return

        explosion = "AAAAAAAAAAAAAAAA*****" #decide what shape the bomb creates

        explosion_list = [random.choice(string.ascii_uppercase) if x == "A" else x for x in explosion] #randomly choose which letters in a 5x5 radius will get bombed and what random letters to place there
        random.shuffle(explosion_list)
        explosion = "".join(explosion_list)
        explosions = [explosion[:3], explosion[3:8], explosion[8:13], explosion[13:18], explosion[18:]]

        bomb_i = random.randint(0, board.width - 5) #randomly chooses where to place the bomb
        bomb_j = random.randint(0, board.height - 5)

        for j in range(3): #place bombed letters one by one
            if board.grid_access[bomb_i][bomb_j + j + 1] == "-" and explosions[0][j] != "*":
                board.cells[bomb_i][bomb_j + j + 1].value = explosions[0][j]

            if board.grid_access[bomb_i + 4][bomb_j + j + 1] == "-" and explosions[4][j] != "*":
                board.cells[bomb_i + 4][bomb_j + j + 1].value = explosions[4][j]

        for i in range(3):
            for j in range(5):
                if board.grid_access[bomb_i + i + 1][bomb_j + j] == "-" and explosions[i + 1][j] != "*":
                    board.cells[bomb_i + i + 1][bomb_j + j].value = explosions[i + 1][j]

        explosion_sound.play()
        self.bombed = False #reset bombed status after

    def check_free(self, width, height, grid_answers, board):
        if self.free:
            for p in range(self.free_num):
                for x in range(100000): #search board for empty/wrong cells to put free letters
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

    def load_from_dict_client(self, data): #we only want the server to send bombs because only the server can keep track of the status consistently
        self.time = data["time"]

        if data["frozen"] and not self.frozen: #sets frozen status to True only once (server will immediately set the status to False after)
            self.frozen = True

        self.bombed = data["bombed"]
        self.free = data["free"]
        self.free_num = data["free_num"]
        self.stage = data["stage"]

    def temp_check(self, board, across_answers, across_numbering, current_time):
        grid_answers = ["".join(board.cells[fill['row']][fill['col'] + x].value for x in range(fill['len'])) for fill in across_numbering]

        if self.time == 0 and across_answers == grid_answers: #compare current board letters with the correct answers
            self.time = current_time

            return True

        return False

    def reset(self): #resets after the game is done
        self.complete = False
        self.time = 0
        self.frozen = False
        self.bombed = False
        self.bombs = 3
        self.freezes = 3
        self.free = False
        self.free_num = 0
        self.stage = 0