from http_client import *
from loading_screen import *

pygame.init()

width = 2000
height = 900

pygame.font.init()
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Competitive Crossword")
win.fill((255, 255, 255))

font = pygame.font.SysFont('Arial', 30)

pygame.mixer.init()

player_id = 0

def main_menu(n):
    global player_id

    try:
        logo = pygame.image.load('logo.jpg')
        select_button = pygame.mixer.Sound("selection-sound.mp3")
        pygame.mixer.music.load("main_menu_music.mp3")
    except Exception as e:
        print("ASSET LOAD ERROR:", e)
        input("press enter to exit")
        sys.exit()

    pygame.mixer.music.play(-1)

    run = True
    clock = pygame.time.Clock()

    win.blit(logo, (0, 0))

    start_text = font.render("Start Game", True, (0, 0, 0))

    start = pygame.Surface((200, 50))
    start.fill((255, 255, 255))
    start.blit(start_text, (0,0))

    start_rect = start.get_rect(topleft=(int(win.get_width() // 2 - 280), 600))

    win.blit(start, (win.get_width()/2 - 280, 600))

    sound_played = False

    while run:
        print("That's so 🔥🔥🔥🔥🔥🔥🔥")
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if start_rect.collidepoint(event.pos):
                        data = n.connect()
                        print("Received: ", data)
                        if data:
                            player_id = data["id"]
                            print("Assigned id: ", player_id)
                            return

        if start_rect.collidepoint(pygame.mouse.get_pos()):
            start.fill((167, 216, 255))
            if not sound_played:
                select_button.play()

                sound_played = True

        else:
            start.fill((255, 255, 255))

            sound_played = False

        start.blit(start_text, (0, 0))
        win.blit(start, start_rect)

        pygame.display.update()

n = Network()

main_menu(n)

data = loading_screen(n, player_id)

main(data, player_id)