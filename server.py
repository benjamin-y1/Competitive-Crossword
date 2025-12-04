import socket
from _thread import *
from urllib.request import Request

from player import Board, Cell
import pickle
import random, os, puz
import pygame
from powers import Player_Status, Status_Request

crosswords = "2025 mondays"
a = random.choice(os.listdir(crosswords))
crossword_path = os.path.join(crosswords, a)

p = puz.read(crossword_path)
numbering = p.clue_numbering()

grid = puz.Grid(p.fill, p.width, p.height)
solution = puz.Grid(p.solution, p.width, p.height)

grid_access = []
answer_access = []

for row in range(p.height):
    grid_access.append(''.join(grid.get_row(row)))
    answer_access.append(''.join(solution.get_row(row)))

grid_numbers = [[0 for x in range(p.width)] for y in range(p.height)]

for clue in numbering.across:
    if clue['num']:
        grid_numbers[clue['row']][clue['col']] = clue['num']

for clue in numbering.down:
    if clue['num']:
        grid_numbers[clue['row']][clue['col']] = clue['num']

print(grid_access)

def temp_check(board):
    corrects = 0

    for fill in numbering.across:
        answer = solution.get_string_for_clue(fill)

        grid_answer = "".join(board.cells[fill['row']][fill['col'] + x].value for x in range(fill['len']))

        if answer == grid_answer:
            # print(f"{answer} <---- wow right word")
            corrects += 1

    for fill in numbering.down:
        answer = solution.get_string_for_clue(fill)

        grid_answer = "".join(board.cells[fill['row'] + x][fill['col']].value for x in range(fill['len']))

        if answer == grid_answer:
            i = 1 #delete later
            # print(f"{answer} <---- wow right word")

    if corrects == len(numbering.across):
        print("wow crossword done")
        return True
    else:
        return False

print(answer_access)

across_locations = []
down_locations = []

for clue in numbering.across:
    if clue['num']:
        location = [clue['row'], clue['col']]

    across_locations.append(location)

for clue in numbering.down:
    if clue['num']:
        location = [clue['row'], clue['col']]

    down_locations.append(location)

print(across_locations)
print(down_locations)

locations = [across_locations, down_locations]

print(locations)

across_clues = []
down_clues = []

for clue in numbering.across:
    answer = solution.get_string_for_clue(clue)

    clue_info = [clue['num'], clue['clue']]

    across_clues.append(clue_info)

for clue in numbering.down:
    answer = solution.get_string_for_clue(clue)

    clue_info = [clue['num'], clue['clue']]

    down_clues.append(clue_info)

clues = [across_clues, down_clues]

print(clues)

#asdfasdfasdfasdfdfasdfs
server = ""
port = 5556

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:

    s.bind((server, port))

except socket.error as e:

    print("This went wrong")

s.listen(2)

print("Waiting for a connection, Server Started")

boards = [Board(p.width, p.height,10, 10, grid_access, grid_numbers, locations), Board(p.width, p.height, 1210, 10, grid_access, grid_numbers, locations)]
statuses = [Player_Status(), Player_Status()]
requests = [Status_Request(), Status_Request()]

timer = 0
clock = pygame.time.Clock()
final_time = None
bomb_flag = True #temporary

def threaded_client(conn, player):
    global timer, final_time, bomb_flag

    conn.send(pickle.dumps(clues))
    conn.send(pickle.dumps(statuses[player]))
    conn.send(pickle.dumps(boards[player]))
    print("Sent Stuff")

    reply = ""
    while True:
        timer += clock.tick(60) / 1000

        try:
            player_request = pickle.loads(conn.recv(2048))
            requests[player] = player_request
            print("Received", player_request)

            data = pickle.loads(conn.recv(16384))
            boards[player] = data
            print("Received", data)

            if temp_check(boards[player]) and not statuses[player].time:
                statuses[player].time = int(timer)

            if statuses[player].time:
                print(f"your final time is {statuses[player].time}")
                print(f"or even better, it's {statuses[player].time // 60} min {statuses[player].time % 60} s")

            if requests[player].bomb:
                statuses[(player + 1) % 2].bombed = True
                x1 = random.randint(0, p.width - 1)
                y1 = random.randint(0, p.height - 1)
                statuses[(player + 1) % 2].bomb_coord = [x1, y1, x1 + 2, y1 + 2 ]

            if not data:
                print("Disconnected")
                break
            else:
                reply = boards[(player + 1) % 2]

            # print("Received: ", data)
            # print("Sending: ", reply)

            requests[player].bomb = False

            conn.sendall(pickle.dumps(requests[player]))

            conn.sendall(pickle.dumps(timer))

            conn.sendall(pickle.dumps(reply))

            conn.sendall(pickle.dumps(statuses[player]))

            if statuses[player].bombed:
                statuses[player].bombed = False #set bombed status to false after flag has been sent to client

        except:
            break

    print("Lost Connection")
    conn.close()

currentPlayer = 0

while True:
    conn, addr = s.accept()
    print("Connected to:", addr)

    start_new_thread(threaded_client, (conn, currentPlayer))
    currentPlayer += 1
    print("hello")

#wowzer
#wowzer2