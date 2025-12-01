import pygame
pygame.font.init()
font = pygame.font.SysFont('Arial', 15)

class Clue:
    def __init__(self, background, text, colour, number):
        self.height = 0
        self.background = background
        self.text = text
        self.colour = colour
        self.number = number
        self.rect = ""
        self.startx = 1000
        self.starty = 10

    def add_line_break(self):
        width = 100
        length = 0
        short = True
        max_length = len(self.text)

        height = font.size(self.text)[1]

        while length <= max_length:
            while short:
                if width < font.size(self.text[:length])[0]:
                    pass

                else:
                    short = False

                length += 1

            index = self.text.rfind(self.text, 0, length)

            self.text = self.text[:index] + "\n" + self.text[index + 1:]

            self.height += height


    def draw(self, win):
        self.add_line_break()

        surface = pygame.Surface((100, self.height))
        surface.fill(self.background)

        text_surface = font.render(self.text, False, self.colour)

        surface.blit(text_surface, (0, 0))

        win.blit(surface, (self.starty, self.startx))