import pygame
import pickle
from player import Cell, Board
from clues import Clue
from network import Network
from powers import Power_ups

pygame.font.init()
cell_font = pygame.font.SysFont('Arial', 27)
cell_corner_font = pygame.font.SysFont("Arial", 15)

width = 2000
height = 900
win = pygame.display.set_mode((width, height))
win.fill((255, 255, 255))

def update(my_board, op_board):
    my_board.check_highlight(win, cell_font, cell_corner_font)
    print("chekced hilighted", my_board)
    my_board.draw(win, cell_font, cell_corner_font)
    print("updated board", my_board)
    op_board.draw(win, cell_font, cell_corner_font)
    print("updated op board", op_board)
    pygame.display.update()


#my_board = Board(10, 10, 10)

def key_pressed(held_letter, my_board, request): #held_letter contains event.key
    letter = pygame.key.name(held_letter).upper() #detects what key is pressed and capitalizes it

    if letter == "RIGHT SHIFT":
        request.bomb = True
    else:
        for i in range(len(my_board.cells)):
            for j in range(len(my_board.cells[i])):
                if my_board.cells[i][j].colour == (253, 217, 3):
                    my_board.move_to_the_next(j, i, win, cell_font, cell_corner_font, letter)
                    my_board.draw(win, cell_font, cell_corner_font)
                    break

            else:
                continue
            break

def main():
    run = True
    clock = pygame.time.Clock()

    request = Power_ups()

    n = Network()
    n.connect()

    clues_text = n.receive_board()
    print("Received clues")

    my_board = n.receive_board()
    print("Received my_board")

    across_clues = [Clue((255, 255, 255), j, (0, 0, 0), i, 800) for i, j in clues_text[0]]
    down_clues = [Clue((255, 255, 255), j, (0,0,0), i, 1000) for i, j in clues_text[1]]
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
    held_letter = None

    delay = 0.5 #wait 0.5 seconds before holding key works
    keys_pressed = {} #dictionary containing the keys and their delay timers

    while run:
        dt = clock.tick(60) / 1000 #get the time of each frame in seconds

        n.send_board(request)
        print("Sent request")

        # request.bomb = False
        # print("reset request")

        n.send_board(my_board)
        print("Sent board")

        timer = n.receive_board()
        print("Received timer", timer)

        op_board = n.receive_board()
        print("Received op_board", op_board)

        # my_status = n.receive_board()
        # print("Received", my_status)
        #
        # if isinstance(my_status, Power_ups):
        #     if my_status.bomb:
        #         print("Oh noo! I got bombed and I'm on fire, now ill never win this game. Boo hoo. Oh well, gonna go bomb someone i guess.")



        # my_status.check_frozen()
        # print("checked frozen")
        # my_status.check_bombed(my_board)
        # print("checked bombed")

        #print(timer)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                held_letter = event.key

                key_pressed(held_letter, my_board, request)
                keys_pressed[held_letter] = delay #initialize delay timer

        pressed_keys = pygame.key.get_pressed() #this part must be outside the for event in pygame.event.get() loop

        if held_letter is not None and pressed_keys[held_letter]:
            if keys_pressed[held_letter] >= 0: #check if delay timer is over or not
                keys_pressed[held_letter] -= dt
            else: #delay timer is over
                keys_pressed[held_letter] = 0
                key_pressed(held_letter, my_board, request)
        print("checked keys")
        #check_highlight(my_board, win, font)
        #my_board.draw(win, font)
        #pygame.display.update()

        update(my_board, op_board)
        print("updated")

# main()