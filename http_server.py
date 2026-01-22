from player import Board
import http.server as server
from crossword import *
from powers import Player_Status
import json
import time
from http.server import ThreadingHTTPServer
from threading import Lock

HOST = "0.0.0.0"
PORT = 9999

#These are the servers version of the clients' statuses, boards
#It also picks a puzzle, and gets all the answers and clues and the dimension of the board
while 1:
    p, grid_access, grid_numbers, answer_access, locations, clues, numbering, solution = choose_crossword()

    if p.width == 15 and p.height == 15: #only choose one that's the right size
        break

boards = [Board(p.height, p.width,10, grid_access, grid_numbers, answer_access, locations), Board(p.height, p.width, 1210, grid_access, grid_numbers, answer_access, locations)]
statuses = [Player_Status(), Player_Status()]
current_player = 0

across_answers = [solution.get_string_for_clue(fill) for fill in numbering.across]
across_numbering = numbering.across #make it easier to send from server to client

timer = 0
start_time = 0
game_started_yet = 0
game_lock = Lock()

#This is the server each method is a different request
class Handler(server.BaseHTTPRequestHandler):
    def do_GET(self): #simple get request for testing
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(bytes("<html><body><h1>HELLO WORLD!</h1></body></html>","utf-8"))

    def do_POST(self): #main post request split into different paths
        global current_player, timer, start_time, game_started_yet, p, grid_access, grid_numbers, answer_access, locations, clues, numbering, solution
        global across_answers, across_numbering

        try:
            content_length = int(self.headers.get('Content-Length', 0))
            self.connection.settimeout(2)  # seconds


            try:
                post_data = self.rfile.read(content_length)
            except TimeoutError:
                self.send_error(408)
                return

            #Each if statement is another path denoted by the / at the end
            #/state is the most used path sends the state of the other board, the different bomb requests during the game
            if self.path == "/state":
                try:
                    with game_lock:
                        data = json.loads(post_data.decode('utf-8'))
                        #print("Received /state data:", data)

                        player_id = data["id"]
                        #print("player_id:", player_id)

                        statuses[player_id].load_from_dict_server(data)

                        timer = int(time.time() - start_time)

                        boards[player_id].load_from_dict(data)
                        body = boards[(player_id + 1) % 2].to_dict()

                        status_data = statuses[player_id].load_to_dict()

                        statuses[player_id].frozen = False
                        statuses[player_id].bombed = False

                        response_data = {"timer": timer, "opponent_time": statuses[(player_id + 1) % 2].time} | body | status_data

                except Exception as e:
                    print("Error in /state:", e)
                    response_data = {"error": str(e)}

            #/join assigns an ID to each client
            elif self.path == "/join":
                with game_lock:
                    player_id = current_player
                    current_player += 1

                    if current_player == 2:
                        game_started_yet = True

                    response_data = {
                        "id": player_id
                    }

            #When a player bombs the other they send a bomb request
            elif self.path == "/bomb_request":
                data = json.loads(post_data.decode('utf-8'))
                player_id = data["id"]
                statuses[(player_id + 1) % 2].bombed = True

                response_data = 0

            elif self.path == "/ice_request":
                data = json.loads(post_data.decode('utf-8'))

                player_id = data["id"]

                statuses[(player_id + 1) % 2].frozen = True

                response_data = 0

            elif self.path == "/win_time_request":
                data = json.loads(post_data.decode('utf-8'))

                player_id = data["id"]

                statuses[(player_id + 1) % 2].time = -1

                response_data = 0

            #This is a query asking whether another player has joined.
            #If yes then it sends all the data to the clients to start the game
            elif self.path == "/has_the_game_started_yet_question_mark":
                with game_lock:
                    player_id = json.loads(post_data.decode('utf-8'))

                    if not game_started_yet:
                        response_data = game_started_yet

                    else:
                        if player_id == 0:
                            start_time = time.time()

                        response_data = {
                            "height": boards[player_id].height,
                            "width": boards[player_id].width,
                            "start_x": boards[player_id].start_x,
                            "grid_access": boards[player_id].grid_access,
                            "grid_numbers": boards[player_id].grid_numbers,
                            "answer_access": boards[player_id].grid_answers,
                            "locations": boards[player_id].locations,
                            "op_height": boards[(player_id + 1) % 2].height,
                            "op_width": boards[(player_id + 1) % 2].width,
                            "op_start_x": boards[(player_id + 1) % 2].start_x,
                            "op_grid_access": boards[(player_id + 1) % 2].grid_access,
                            "op_grid_numbers": boards[(player_id + 1) % 2].grid_numbers,
                            "op_answer_access": boards[(player_id + 1) % 2].grid_answers,
                            "op_locations": boards[(player_id + 1) % 2].locations,
                            "clues" : clues,
                            "across_answers" : across_answers,
                            "across_numbering" : across_numbering
                        }

            elif self.path == "/end_game":
                if current_player == 2:
                    current_player = 0
                    response_data = 0
                    game_started_yet = False

                    while 1:
                        p, grid_access, grid_numbers, answer_access, locations, clues, numbering, solution = choose_crossword()

                        if p.width == 15 and p.height == 15:
                            break

                    for b in boards:
                        b.height = p.height
                        b.width = p.width
                        b.grid_access = grid_access
                        b.grid_numbers = grid_numbers
                        b.grid_answers = answer_access
                        b.direction = "horizontal"
                        b.locations = locations
                        b.current_cell = [0, 0]
                        b.last_clicked_cell = None

                    for s in statuses:
                        s.reset()

                    across_answers = [solution.get_string_for_clue(fill) for fill in numbering.across]
                    across_numbering = numbering.across

            else:
                response_data = {"error": "Unknown path"}

            #Sends the responses
            response = json.dumps(response_data).encode("utf-8") #encypts the response and makes it into a json
            self.send_response(200)
            self.send_header("Content-Type", "application/json") #sends a header telling what type of content is going to be sent and the length of it
            self.send_header("Content-Length", str(len(response)))
            self.end_headers() #tells the end of the header
            self.wfile.write(response) #sends the response

        except Exception as e:
            print("Server error:", e)
            response = json.dumps({"error": str(e)}).encode("utf-8")
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()
            self.wfile.write(response)

server = ThreadingHTTPServer((HOST, PORT), Handler)
print("Server is running...")

server.serve_forever()
server.server_close()
print("Server stopped...")