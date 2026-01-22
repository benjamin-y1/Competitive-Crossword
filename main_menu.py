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

    icon = pygame.image.load('icon.png')
    pygame.display.set_icon(icon)

    pygame.mixer.music.play(-1)

    run = True
    clock = pygame.time.Clock()

    win.blit(logo,(200, 0))

    start = pygame.Surface((200, 50)) #this is a button
    start_rect = start.get_rect(center=(1000, 600))

    start_text = font.render("Start Game", True, (0, 0, 0))
    text_rect = start_text.get_rect(center=(start.get_width() // 2, start.get_height() // 2))

    sound_played = False

    while run:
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
                        if data:
                            player_id = data["id"]
                            return

        if start_rect.collidepoint(pygame.mouse.get_pos()):
            start.fill((167, 216, 255))
            start.blit(start_text, text_rect)

            if not sound_played:
                select_button.play()

                sound_played = True

        else:
            start.fill((255, 255, 255))
            start.blit(start_text, text_rect)

            sound_played = False

        win.blit(start, start_rect)

        pygame.display.update()

while 1:
    n = Network()
    main_menu(n)

    data = loading_screen(n, player_id)

    main(data, player_id)
    player_id = None