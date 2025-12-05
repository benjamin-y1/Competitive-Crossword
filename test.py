import pygame
import pickle
from player import Cell, Board
from clues import Clue
from network import Network

pygame.font.init()
cell_font = pygame.font.SysFont('Arial', 27)
cell_corner_font = pygame.font.SysFont("Arial", 15)

width = 1500
height = 900
win = pygame.display.set_mode((width, height))
win.fill((255, 255, 255))

def update(my_board, op_board):
    my_board.check_highlight(win, cell_font, cell_corner_font)
    my_board.draw(win, cell_font, cell_corner_font)
    op_board.draw(win, cell_font, cell_corner_font)
    pygame.display.update()

#my_board = Board(10, 10, 10)

def key_pressed(held_letter, my_board): #held_letter contains event.key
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

def main():
    run = True
    clock = pygame.time.Clock()
    n = Network()
    n.connect()

    clues_text = n.receive_board()
    my_board = n.receive_board()
    across_clues = [Clue((255, 255, 255), j, (0, 0, 0), i, 800) for i, j in clues_text[0]]
    down_clues = [Clue((255, 255, 255), j, (0,0,0), i, 1000) for i, j in clues_text[1]]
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

    held_letter = None

    delay = 0.5 #wait 0.5 seconds before holding key works
    keys_pressed = {} #dictionary containing the keys and their delay timers

    while run:

        dt = clock.tick(60) / 1000 #get the time of each frame in seconds

        n.send_board(my_board)
        timer = n.receive_board()
        op_board = n.receive_board()
        my_status = n.receive_board()

        my_status.check_frozen()
        my_status.check_bombed(my_board)

        #print(timer)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                held_letter = event.key

                key_pressed(held_letter, my_board)
                keys_pressed[held_letter] = delay #initialize delay timer

        pressed_keys = pygame.key.get_pressed() #this part must be outside the for event in pygame.event.get() loop

        if held_letter is not None and pressed_keys[held_letter]:
            if keys_pressed[held_letter] >= 0: #check if delay timer is over or not
                keys_pressed[held_letter] -= dt
            else: #delay timer is over
                keys_pressed[held_letter] = 0
                key_pressed(held_letter, my_board)

        #check_highlight(my_board, win, font)
        #my_board.draw(win, font)
        #pygame.display.update()

        if my_board.direction == "horizontal":
            new_clue = highlight_clue(my_board, across_numbers, current_clue)
        else:
            new_clue = highlight_clue(my_board, down_numbers, current_clue)

        current_clue = new_clue

        update(my_board, op_board)

print("Thank you for playing!")
print("Wowzers")

main()