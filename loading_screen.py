import sys
import pygame

width = 2000
height = 900

pygame.font.init()
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Competitive Crossword")
win.fill((255, 255, 255))

font = pygame.font.SysFont('Arial', 100)

def loading_screen(n, data):
    print("entered loading screen")
    run = True
    clock = pygame.time.Clock()

    start_text = ["loading", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]

    start_font = font.render("loading", True, (0, 0, 0))

    start = pygame.Surface((2000, 900))
    start.fill((255, 255, 255))
    start.blit(start_font, (0,0))

    win.blit(start, (0, 0))

    delay = 1

    text_counter = 0
    print("created things blited screen")

    while run:
        print("game ticked")
        dt = clock.tick(60) / 1000

        temp = n.has_the_game_started_yet_question_mark(data)
        print("sent start query and received answer")

        if not temp:
            pass
        else:
            print("bout to leave with this print, ", temp)
            return temp


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()

        if delay - dt <= 0:
            if font.size(start_text[text_counter])[0] >= width:
                text_counter += 1
                start_text[text_counter] += " ."

            else:
                start_text[text_counter] = start_text[text_counter] + " ."

            y = 0

            for line in start_text:
                text_surface = font.render(line, True, (0, 0, 0))
                start.blit(text_surface, (0, y))
                y += font.size(start_text[0])[1]/2

            win.blit(start, (0, 0))

            delay = 1

        else:
            delay -= dt

        pygame.display.update()

# loading_screen()