import socket
from _thread import *
from player import Board, Cell
import pickle
import random, os, puz
import pygame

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
    for fill in numbering.across:
        answer = solution.get_string_for_clue(fill)

        grid_answer = "".join(board.cells[fill['row']][fill['col'] + x].value for x in range(fill['len']))

        if answer == grid_answer:
            print(f"{answer} <---- wow right word")

    for fill in numbering.down:
        answer = solution.get_string_for_clue(fill)

        grid_answer = "".join(board.cells[fill['row'] + x][fill['col']].value for x in range(fill['len']))

        if answer == grid_answer:
            print(f"{answer} <---- wow right word")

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

timer = 0
clock = pygame.time.Clock()

def threaded_client(conn, player):
    global timer

    conn.send(pickle.dumps(clues))
    conn.send(pickle.dumps(boards[player]))
    reply = ""
    while True:
        timer += clock.tick(60) / 1000
        print(timer // 1)

        try:
            data = pickle.loads(conn.recv(16384))
            boards[player] = data
            temp_check(boards[player])

            if not data:
                print("Disconnected")
                break
            else:
                reply = boards[(player + 1) % 2]

            # print("Received: ", data)
            # print("Sending: ", reply)

            conn.sendall(timer)
            conn.sendall(pickle.dumps(reply))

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