import socket
from _thread import *
from player import Board, Cell
import pickle
import http.server as server
import random, os, puz
import pygame
from crossword import *
from powers import Player_Status

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

class Handler(server.BaseHTTPRequestHandler):
    def do_POST(self):

        self.send_response(200)

SERVER = ("", 5555)
httpd = server.HTTPServer(SERVER, Handler)
httpd.serve_forever()

try:

    s.bind((server, port))

except socket.error as e:

    print("This went wrong")

s.listen(2)

boards = [Board(p.width, p.height,10, 10, grid_access, grid_numbers, answer_access, locations), Board(p.width, p.height, 1210, 10, grid_access, grid_numbers, answer_access, locations)]
statuses = [Player_Status(), Player_Status()]

timer = 0
clock = pygame.time.Clock()
final_time = None
bomb_flag = True #temporary
print("initilized clock and stuff")

print("Waiting for a connection, Server Started")

def threaded_client(conn, player):
    global timer, final_time, bomb_flag

    conn.send(pickle.dumps(currentPlayer))

    if currentPlayer == 2:
        conn.send(pickle.dumps(clues))
        conn.send(pickle.dumps(boards[player]))
        print("Sent Stuff")

        reply = ""
        while True:
            timer += clock.tick(60) / 1000

            try:
                bomb_request = pickle.loads(conn.recv(30))

                if bomb_request:
                    statuses[(player + 1) % 2].bombed = True

                data = pickle.loads(conn.recv(16500))

                print("Received player board", data)
                boards[player] = data
                print("Assinged player board", data)

                if temp_check(boards[player]) and not statuses[player].time:
                    statuses[player].time = int(timer)
                print("calculated final time")

                if statuses[player].time:
                    print(f"your final time is {statuses[player].time}")
                    print(f"or even better, it's {statuses[player].time // 60} min {statuses[player].time % 60} s")
                print("Checked Final Time")

                if statuses[player].time:
                    statuses[(player + 1) % 2].bombed = True
                print("Updated Statuses")

                if int(timer) % 5 == 0:
                    statuses[player].free = True

                if int(timer) % 5 == 1:
                    statuses[player].free = False

                if not data:
                    print("Disconnected")
                    break
                else:
                    reply = boards[(player + 1) % 2]
                    print("assigend", reply)

                # print("Received: ", data)
                # print("Sending: ", reply)

                conn.sendall(pickle.dumps(timer))
                conn.sendall(pickle.dumps(reply)) # op_board
                conn.sendall(pickle.dumps(statuses[player])) # my status
                print("Sent Info")

                # if statuses[player].bombed:
                #     statuses[player].bombed = False #set bombed status to false after flag has been sent to client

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