from clues import Clue
from http_network import Network
from player import Board
from powers import *
import ctypes
import os
import pygame
import sys

if os.name == "nt": #make the screen smaller without having to edit every number in the code
    ctypes.windll.user32.SetProcessDPIAware()

pygame.mixer.init()

try: #load sound effects
    explosion_sound = pygame.mixer.Sound("roblox-rocket-explosion.mp3")
    ice_sound = pygame.mixer.Sound("ice sound.mp3")
except Exception as e:
    print("ASSET LOAD ERROR:", e)
    input("press enter to exit")
    sys.exit()

pygame.font.init()
cell_font = pygame.font.SysFont('Arial', 27)
cell_corner_font = pygame.font.SysFont("Arial", 15)

player_id = None

width = 2000
height = 900
win = pygame.display.set_mode((width, height))
win.fill((255, 255, 255))

ice_layer = pygame.Surface((width, height), pygame.SRCALPHA)
ice_layer.fill((180, 225, 255, 80)) #set up blue overlay

bomb_request = 0
ice_request = 0
win_time_request = 0

n = Network()

def update(my_board, op_board, my_status):
    if not my_status.time: #stop updating board after game is done
        if not my_status.frozen: #stop updating board when player is frozen
            my_board.check_highlight(win, cell_font, cell_corner_font)

        my_board.draw(win, cell_font, cell_corner_font)
        op_board.op_draw(win, cell_font, cell_corner_font)

def update_frozen():
    global ice_layer #blit blue overlay if frozen

    win.blit(ice_layer, (0, 0))

def key_pressed(held_letter, my_board): #held_letter contains event.key
    if held_letter == "shift tab": #shift tab is different because it needs two keys at once
        letter = "SHIFT TAB"
    else:
        letter = pygame.key.name(held_letter).upper() #detects what key is pressed and capitalizes it

    for i in range(len(my_board.cells)): #find which cell is currently highlighted then perform necessary actions
        for j in range(len(my_board.cells[i])):
            if my_board.cells[i][j].colour == (253, 217, 3):
                my_board.move_to_the_next(j, i, win, cell_font, cell_corner_font, letter)
                my_board.draw(win, cell_font, cell_corner_font)
                break
        else:
            continue
        break

def highlight_clue(my_board, numbers, current_clue):
    a, b = my_board.find_clue()
    new_clue = numbers.get(my_board.grid_numbers[a][b])

    if new_clue != current_clue:
        current_clue.whiten(win) #unhighlight previous clue
        new_clue.highlight_blue(win) #highlight current clue
        current_clue = new_clue

    return current_clue

def blit_timer(current_min, current_s):
    timer_font = pygame.font.SysFont('Arial', 15)

    if current_s < 10:
        time_text = f"current time: {current_min}:0{current_s}"
    else:
        time_text = f"current time: {current_min}:{current_s}"
    
    text_surface = timer_font.render(time_text, True, (0, 0, 0))

    surface = pygame.Surface((120, 20))
    surface.fill((255, 255, 255))

    surface.blit(text_surface, (0, 0))

    win.blit(surface, (800, 750))

def you_win(my_status):
    timer_font = pygame.font.SysFont('Arial', 100)

    try:
        if my_status.time > 0: #blit "you win" if you win
            win_text = ["you win.", "your time:", f"{my_status.time // 60} min", f"{my_status.time % 60} s"]

            y = 0

            for line in win_text:
                text_surface = timer_font.render(line, True, (0, 0, 0))
                surface = pygame.Surface((500, 140))
                surface.fill((255, 255, 255))
                surface.blit(text_surface, (0, 0))
                win.blit(surface, (800, y))

                y += 120

        elif my_status.time < 0: #blit "you lose" if you lose
            text_surface2 = timer_font.render("you lose", True, (0, 0, 0))
            surface2 = pygame.Surface((500, 500))
            surface2.fill((255, 255, 255))
            surface2.blit(text_surface2, (0, 0))
            win.blit(surface2, (800, 0))
    except:
        pass

def draw_current_time_stage(my_status):
    font = pygame.font.SysFont('Arial', 15)
    text_surface = font.render(f"time stage: {my_status.stage}", True, (0, 0, 0))

    surface = pygame.Surface((100, 20))
    surface.fill((255, 255, 255))

    surface.blit(text_surface, (0, 0))

    win.blit(surface, (1000, 750))

def draw_new_time_stage(yes, my_status): #set yes to True if we want blit
    rect = pygame.Rect(800, 770, 300, 20) #use this rect to overwrite the text after we want it gone

    if yes: #blit new time stage notice when wanted
        font = pygame.font.SysFont('Arial', 15)
        text_surface = font.render(f"new time stage reached, {my_status.free_num} free letters given", True, (0, 0, 0))

        surface = pygame.Surface((300, 20))
        surface.fill((255, 255, 255))

        surface.blit(text_surface, (0, 0))

        win.blit(surface, (800, 770))

    else: #when we want it gone, blit white rect on top to erase
        win.fill((255, 255, 255), rect)

def draw_frozen_notice(my_status):
    if my_status.frozen: #blit "you are frozen"
        font = pygame.font.SysFont('Arial', 35)
        text_surface = font.render(f"you are FROZEN!!", True, (0, 0, 0))

        surface = pygame.Surface((300, 500))
        surface.fill((255, 255, 255))

        surface.blit(text_surface, (0, 0))

        win.blit(surface, (800, 200))

def blit_bomb(my_status): #blit bomb icon and number of bombs remaining
    global bomb_icon, bomb_rect

    font = pygame.font.SysFont('Arial', 30)
    text_surface = font.render(f"{my_status.bombs}", True, (0, 0, 0))

    surface = pygame.Surface((300, 100))
    surface.fill((255, 255, 255))

    surface.blit(text_surface, (0, 0))

    win.blit(surface, (800, 850))

    bomb_icon = pygame.image.load("bomb icon 2.png")
    bomb_rect = bomb_icon.get_rect(topleft=(820, 840))

    win.blit(bomb_icon, bomb_rect)

def blit_ice(my_status): #blit ice cube icon and number of freezes remaining
    global ice_icon, ice_rect

    font = pygame.font.SysFont('Arial', 30)
    text_surface = font.render(f"{my_status.freezes}", True, (0, 0, 0))

    surface = pygame.Surface((300, 100))
    surface.fill((255, 255, 255))

    surface.blit(text_surface, (0, 0))

    win.blit(surface, (1000, 850))

    ice_icon = pygame.image.load("ice cube icon 2.jpg")
    ice_rect = ice_icon.get_rect(topleft=(1020, 840))

    win.blit(ice_icon, ice_rect)

def draw_clues(across_clues, down_clues):
    across_heights = [10] #initial heights for each column of clues
    down_heights = [10]

    try:
        for i in range(len(across_clues)): #draw each clue with each one below the previous one
            across_clues[i].starty = sum(across_heights)
            across_clues[i].draw(win)

            across_heights.append(across_clues[i].height)

        for i in range(len(down_clues)):
            down_clues[i].starty = sum(down_heights)
            down_clues[i].draw(win)

            down_heights.append(down_clues[i].height)
    except:
        print("Couldn't Draw Clue: 2")

def main(data, player_id):
    global bomb_icon, bomb_rect

    win.fill((255, 255, 255)) #clear loading screen

    #receive information on both player boards, current player's status, and other board details
    my_board = Board(data["height"], data["width"], data["start_x"], data["grid_access"], data["grid_numbers"], data["answer_access"], data["locations"])
    op_board = Board(data["op_height"], data["op_width"], data["op_start_x"], data["op_grid_access"], data["op_grid_numbers"], data["op_answer_access"], data["op_locations"])
    my_status = Player_Status()
    clues_text = data["clues"]
    across_answers = data["across_answers"]
    across_numbering = data["across_numbering"]

    run = True
    clock = pygame.time.Clock()

    across_clues = [Clue((255, 255, 255), j, (0, 0, 0), i, 800) for i, j in clues_text[0]] #create list of clues
    down_clues = [Clue((255, 255, 255), j, (0, 0, 0), i, 1000) for i, j in clues_text[1]]
    across_numbers = {c.number: c for c in across_clues} #create list of number locations on the board
    down_numbers = {c.number: c for c in down_clues}

    current_clue = across_numbers[1]

    draw_clues(across_clues, down_clues)

    my_board.draw(win, cell_font, cell_corner_font)

    last_time = -1
    held_letter = None
    shift_held = None

    delay = 0.5  # wait 0.5 seconds before holding key works
    keys_pressed_delays = {}  # dictionary containing the keys and their delay timers
    keys = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
            "v", "w", "x", "y", "z",
            "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U",
            "V", "W", "X", "Y", "Z",
            "tab", "space", "backspace", "return", "up", "left", "right", "down", "left shift", "right shift"] #list of possible keys to press
    current_stage = 0
    stage_delay = 10 #delay only for blitting the text
    win_drawn = False
    frozen_delay = 10 #delay for waiting out your freeze
    freeze_delay = 10 #delay for using a freeze powerup
    ice_flag = False

    while run:
        dt = clock.tick(60) / 1000 #get the time of each frame in seconds

        player = {"id" : player_id} #receive current player
        board_dict = my_board.to_dict()

        data = player | board_dict | my_status.load_to_dict()

        received_data = n.get_state(data) #n is an instance of the Network class
        op_board.load_from_dict(received_data) #can't send python classes over json so the data for the boards is converted to a dict which is sendable over json
        my_status.load_from_dict_client(received_data)

        if received_data.get("opponent_time", 0) > 0: #receive information that player has lost
            my_status.time = -1

        timer = received_data["timer"] #constantly receive the current time

        frozen_delay = my_status.check_frozen(frozen_delay, dt, ice_sound) #check for powerups sent by other player
        my_status.check_bombed(my_board, explosion_sound)

        current_time = int(timer)
        current_min = int(current_time // 60)
        current_s = int(current_time % 60)

        if current_time != last_time: #check if a time stage has been reached
            if int(timer) == 300: #if so, set current time stage and number of free letters to be given
                my_status.stage = 1
                my_status.free_num = 15
                my_status.free = True
            elif int(timer) == 480:
                my_status.stage = 2
                my_status.free_num = 10
                my_status.free = True
            elif int(timer) == 600:
                my_status.stage = 3
                my_status.free_num = 10
                my_status.free = True
            elif int(timer) > 600 and int(timer) % 30 == 0:
                my_status.stage += 1
                my_status.free_num = 5
                my_status.free = True

        my_status.check_free(my_board.width, my_board.height, my_board.grid_answers, my_board) #give free letters

        last_time = current_time

        if my_status.temp_check(my_board, across_answers, across_numbering, current_time): #check if current player has won and contact the server if so
            data = {"id": player_id}
            n.win_time_request(data)

        if freeze_delay != 10: #decrease freeze delay if currently frozen
            freeze_delay -= dt

            if freeze_delay <= 0:
                freeze_delay = 10

        if my_status.time and not win_drawn: #update board for the final time
            my_board.draw(win, cell_font, cell_corner_font)
            pygame.display.update()
            win_drawn = True

        if my_status.stage != current_stage: #decrease delay to erase the new time stage notice
            stage_delay -= dt
            draw_new_time_stage(True, my_status)

            if stage_delay <= 0:
                draw_new_time_stage(False, my_status)
                current_stage = my_status.stage
                stage_delay = 10

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()

            if not my_status.time and not my_status.frozen: #freezes player after they complete the crossword or when frozen by powerup
                if event.type == pygame.KEYDOWN:
                    if event.key != pygame.K_BACKSPACE:
                        my_board.current_clue = [0, 0]

                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT: 
                        shift_held = True
                    elif event.key == pygame.K_TAB or event.key == pygame.K_RETURN:
                        if shift_held:
                            held_letter = "shift tab" #check if shift &AND& tab are held but only if shift is pressed first then tab
                        elif event.key == pygame.K_TAB:
                            held_letter = pygame.K_TAB
                        else:
                            held_letter = pygame.K_RETURN

                        key_pressed(held_letter, my_board) #run key_pressed function after tab is pressed
                        keys_pressed_delays[held_letter] = delay #initialize delay timer for currently held key
                    else:
                        held_letter = event.key
                        key_name = pygame.key.name(held_letter)

                        if key_name in keys: #check if key is in list of valid keybinds
                            key_pressed(held_letter, my_board)
                            keys_pressed_delays[held_letter] = delay
                        else:
                            held_letter = None

                if event.type == pygame.KEYUP: #only really bother checking key-ups for shift and tab
                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                        shift_held = False
                        held_letter = None
                    elif event.key == pygame.K_TAB or event.key == pygame.K_RETURN:
                        held_letter = None
                    elif held_letter == event.key:
                        held_letter = None

                if event.type == pygame.MOUSEBUTTONDOWN: #check if a powerup has been clicked and if you have any of that powerup remaining
                    if event.button == 1:
                        if bomb_rect.collidepoint(event.pos) and my_status.bombs > 0:
                            data = {"id" : player_id}
                            explosion_sound.play()
                            my_status.bombs -= 1

                            n.bomb_request(data) #tell the server that a powerup has been sent

                        if ice_rect.collidepoint(event.pos) and my_status.freezes > 0 and freeze_delay == 10:
                            data = {"id" : player_id}
                            my_status.freezes -= 1
                            freeze_delay -= dt #initialize delay timer

                            n.ice_request(data)

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if my_status.time: #resets everything to how it was before the game start to prepare for the next game.
                        win.fill((255, 255, 255))
                        my_status.reset()
                        n.end_game()
                        return

        currently_pressed_keys = pygame.key.get_pressed()  # this part must be outside the for event in pygame.event.get() loop

        #when you hold a key, there is a short delay before the key's function runs repeatedly
        if held_letter == "shift tab" or held_letter is not None and currently_pressed_keys[held_letter]:
            if keys_pressed_delays[held_letter] >= 0: #check if delay timer is over or not
                keys_pressed_delays[held_letter] -= dt
            else: #delay timer is over
                keys_pressed_delays[held_letter] = 0
                key_pressed(held_letter, my_board)

        if my_board.direction == "horizontal": #highlight clue based on direction
            new_clue = highlight_clue(my_board, across_numbers, current_clue)
        else:
            new_clue = highlight_clue(my_board, down_numbers, current_clue)

        current_clue = new_clue

        update(my_board, op_board, my_status) #update board and blit everything after

        blit_timer(current_min, current_s)
        you_win(my_status)
        draw_current_time_stage(my_status)
        draw_frozen_notice(my_status)
        blit_bomb(my_status)
        blit_ice(my_status)

        if my_status.frozen:
            update_frozen()
            ice_flag = True
        elif ice_flag:
            win.fill((255, 255, 255))
            draw_clues(across_clues, down_clues)
            ice_flag = False

        pygame.display.update()