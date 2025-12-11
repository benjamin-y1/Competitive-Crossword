import sys
import test
import pygame

width = 2000
height = 900

win = pygame.display.set_mode((width, height))
win.fill((255, 255, 255))
font = pygame.font.SysFont('Arial', 30)

def main_menu():
    run = True
    clock = pygame.time.Clock()

    logo = pygame.image.load('logo.jpg')

    win.blit(logo, (0, 0))

    start_text = font.render("Start Game", True, (0, 0, 0))

    start = pygame.Surface((200, 50))
    start.fill((255, 255, 255))
    start.blit(start_text, (0,0))

    win.blit(start, (0, 200))

    while run:

        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()



        pygame.display.update()

main_menu()


