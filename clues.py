import pygame
pygame.font.init()
font = pygame.font.SysFont('Arial', 15)

class Clue:
    def __init__(self, background, text, colour, number, startx):
        self.height = font.size("Tg")[1]
        self.background = background #background colour
        self.old_text = str(number) + "." + " " + text
        self.new_text = ""
        self.colour = colour
        self.number = number
        self.rect = ""
        self.startx = startx
        self.starty = self.height
        self.width = 200

    def add_line_break(self):
        width = self.width
        length = 0
        max_length = len(self.old_text)

        height = font.size(self.old_text)[1]

        while len(self.old_text) != 0:
            if font.size(self.old_text)[0] < width:
                break

            while True:
                if width >= font.size(self.old_text[:length])[0]:
                    length += 1

                else:
                    break

            index = self.old_text.rfind(" ", 0, length)

            if index == -1:
                break

            self.new_text += self.old_text[:index] + "\n"

            self.old_text = self.old_text[index + 1:]

            self.height += height

            length  = 0

        self.new_text += self.old_text
        self.old_text = ""

    def draw(self, win):
        try:
            self.add_line_break()

            surface = pygame.Surface((self.width, self.height))
            surface.fill(self.background)

            y = 0

            for line in self.new_text.split("\n"):
                text_surface = font.render(line, True, self.colour)
                print(line)
                surface.blit(text_surface, (0, y))
                y += text_surface.get_height()

            win.blit(surface, (self.startx, self.starty))

            return self.height

        except:
            print("Couldn't Draw Clue")

    def whiten(self, win):
        white = (255, 255, 255)

        self.background = white
        self.draw(win)

    def highlight_blue(self, win):
        blue = (167, 216, 255)

        self.background = blue
        self.draw(win)