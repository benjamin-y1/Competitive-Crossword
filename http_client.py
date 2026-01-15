import os
import ctypes
import sys
import pygame
from player import Board
from clues import Clue
from http_network import Network
from powers import *

if os.name == "nt":
    ctypes.windll.user32.SetProcessDPIAware()

pygame.mixer.init()

try:
    explosion_sound = pygame.mixer.Sound("roblox-rocket-explosion.mp3")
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

bomb_request = 0

# bomb_text = start_text = cell_font.render("bomb", True, (255, 255, 255))
bomb_button = pygame.Surface((200, 500))
bomb_button.fill((0, 0, 0))

# bomb_button.blit(bomb_text, (0, 0))

win.blit(bomb_button, (345, 857))

bomb_rect = bomb_button.get_rect(topleft = (345, 857))

n = Network()

def update(my_board, op_board, my_status):
    if not my_status.time:
        my_board.check_highlight(win, cell_font, cell_corner_font)
        print("chekced hilighted", my_board)
        my_board.draw(win, cell_font, cell_corner_font)
        print("updated board", my_board)
        op_board.draw(win, cell_font, cell_corner_font)
        print("updated op board", op_board)

    pygame.display.update()

def key_pressed(held_letter, my_board): #held_letter contains event.key
    if held_letter == "shift tab":
        letter = "SHIFT TAB"
    else:
        letter = pygame.key.name(held_letter).upper() #detects what key is pressed and capitalizes it

    for i in range(len(my_board.cells)):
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
        current_clue.whiten(win)
        new_clue.highlight_blue(win)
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

    win.blit(surface, (800, 800))

def you_win(my_status):
    timer_font = pygame.font.SysFont('Arial', 100)
    print(my_status.time)
    try:
        if my_status.time > 0:
            win_text = ["you win", "your time:", f"{my_status.time // 60} min", f"{my_status.time % 60} s"]

            y = 0

            for line in win_text:
                text_surface = timer_font.render(line, True, (0, 0, 0))
                surface = pygame.Surface((500, 140))
                surface.fill((255, 255, 255))
                surface.blit(text_surface, (0, 0))
                win.blit(surface, (50, y))

                y += 120

        elif my_status.time < 0:
            text_surface2 = timer_font.render("you lose", True, (0, 0, 0))
            surface2 = pygame.Surface((500, 500))
            surface2.fill((255, 255, 255))
            surface2.blit(text_surface2, (0, 0))
            win.blit(surface2, (1000, 50))
    except:
        pass

def draw_current_time_stage(my_status):
    font = pygame.font.SysFont('Arial', 15)
    text_surface = font.render(f"time stage: {my_status.stage}", True, (0, 0, 0))

    surface = pygame.Surface((100, 20))
    surface.fill((255, 255, 255))

    surface.blit(text_surface, (0, 0))

    win.blit(surface, (1000, 800))

def draw_new_time_stage(yes, my_status):
    rect = pygame.Rect(500, 800, 300, 20) #use this rect to overwrite the text after we want it gone

    if yes:
        font = pygame.font.SysFont('Arial', 15)
        text_surface = font.render(f"new time stage reached, {my_status.free_num} free letters given", True, (0, 0, 0))

        surface = pygame.Surface((300, 20))
        surface.fill((255, 255, 255))

        surface.blit(text_surface, (0, 0))

        win.blit(surface, (800, 830))

    else:
        win.fill((255, 255, 255), rect)

def main(data, player_id):
    print(data)
    print("yes")

    my_board = Board(data["height"], data["width"], data["start_x"], data["grid_access"], data["grid_numbers"], data["answer_access"], data["locations"])
    op_board = Board(data["op_height"], data["op_width"], data["op_start_x"], data["op_grid_access"], data["op_grid_numbers"], data["op_answer_access"], data["op_locations"])
    my_status = Player_Status()

    clues_text = data["clues"]
    across_answers = data["across_answers"]
    across_numbering = data["across_numbering"]

    run = True
    clock = pygame.time.Clock()

    across_clues = [Clue((255, 255, 255), j, (0, 0, 0), i, 800) for i, j in clues_text[0]]
    down_clues = [Clue((255, 255, 255), j, (0, 0, 0), i, 1000) for i, j in clues_text[1]]
    across_numbers = {c.number: c for c in across_clues}
    down_numbers = {c.number: c for c in down_clues}

    current_clue = across_numbers[1]

    across_heights = [10]
    down_heights = [10]

    try:
        for i in range(len(across_clues)):
            across_clues[i].starty = sum(across_heights)
            across_clues[i].draw(win)

            across_heights.append(across_clues[i].height)

        for i in range(len(down_clues)):
            down_clues[i].starty = sum(down_heights)
            down_clues[i].draw(win)

            down_heights.append(down_clues[i].height)
    except:
        print("Couldn't Draw Clue: 2")

    my_board.draw(win, cell_font, cell_corner_font)

    last_time = -1
    held_letter = None
    shift_held = None

    delay = 0.5  # wait 0.5 seconds before holding key works
    keys_pressed = {}  # dictionary containing the keys and their delay timers
    keys = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
            "v", "w", "x", "y", "z",
            "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U",
            "V", "W", "X", "Y", "Z",
            "tab", "space", "backspace", "return", "up", "left", "right", "down", "left shift", "right shift"]
    current_stage = 0
    stage_delay = 10 #delay only for blitting the text

    while run:
        dt = clock.tick(60) / 1000 #get the time of each frame in seconds

        player = {"id" : player_id}
        board_dict = my_board.to_dict()

        data = player | board_dict
        print(data)

        received_data = n.get_state(data)
        op_board.load_from_dict(received_data)
        my_status.load_from_dict(received_data)

        timer = received_data["timer"]

        my_status.check_frozen()
        my_status.check_bombed(my_board)
        my_status.check_free(my_board.width, my_board.height, my_board.grid_answers, my_board)

        current_time = int(timer)
        current_min = int(current_time // 60)
        current_s = int(current_time % 60)

        if current_time != last_time:
            if int(timer) == 5:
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

        last_time = current_time

        blit_timer(current_min, current_s)
        my_status.temp_check(my_board, across_answers, across_numbering, current_time)
        you_win(my_status)
        draw_current_time_stage(my_status)

        if my_status.stage != current_stage:
            stage_delay -= dt
            draw_new_time_stage(True, my_status)

            if stage_delay <= 0:
                draw_new_time_stage(False, my_status)
                current_stage = my_status.stage
                stage_delay = 2

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()

            if not my_status.time: #freezes player after they complete the crossword
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                        shift_held = True
                    elif event.key == pygame.K_TAB or event.key == pygame.K_RETURN:
                        if shift_held:
                            held_letter = "shift tab"
                        elif event.key == pygame.K_TAB:
                            held_letter = pygame.K_TAB
                        else:
                            held_letter = pygame.K_RETURN

                        key_pressed(held_letter, my_board)
                        keys_pressed[held_letter] = delay
                    else:
                        held_letter = event.key
                        key_name = pygame.key.name(held_letter)

                        if key_name in keys:
                            key_pressed(held_letter, my_board)
                            keys_pressed[held_letter] = delay #initialize delay timer
                        else:
                            held_letter = None

                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                        shift_held = False
                        held_letter = None
                    elif event.key == pygame.K_TAB or event.key == pygame.K_RETURN:
                        shift_held = False
                        held_letter = None
                    elif held_letter == event.key:
                        held_letter = None

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if bomb_rect.collidepoint(event.pos):
                        explosion_sound.play()
                        data = {"id" : player_id,
                                "bomb_coord" : [0, 0, random.randint(0, 15), random.randint(0, 15)]}

                        n.bomb_request(data)

        pressed_keys = pygame.key.get_pressed()  # this part must be outside the for event in pygame.event.get() loop

        if held_letter == "shift tab" or held_letter is not None and pressed_keys[held_letter]:
            if keys_pressed[held_letter] >= 0: #check if delay timer is over or not
                keys_pressed[held_letter] -= dt
            else: #delay timer is over
                keys_pressed[held_letter] = 0
                key_pressed(held_letter, my_board)

        if my_board.direction == "horizontal":
            new_clue = highlight_clue(my_board, across_numbers, current_clue)
        else:
            new_clue = highlight_clue(my_board, down_numbers, current_clue)

        print(bomb_request)

        current_clue = new_clue

        update(my_board, op_board, my_status)

        win.blit(bomb_button, bomb_rect.topleft)

print("Thank you for playing!")
print("Wowzers")

#main()
