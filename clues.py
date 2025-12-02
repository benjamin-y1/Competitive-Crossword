import pygame
pygame.font.init()
font = pygame.font.SysFont('Arial', 20)

class Clue:
    def __init__(self, background, text, colour, number):
        self.height = font.size("Tg")[1]
        self.background = background
        self.text = text
        self.colour = colour
        self.number = number
        self.rect = ""
        self.startx = 1000
        self.starty = self.height

    def add_line_break(self):
        width = 150
        length = 0
        max_length = len(self.text)

        height = font.size(self.text)[1]

        while length <= max_length:
            if font.size(self.text)[0] > width:
                short = True
            else:
                break

            start = length

            while short:

                if width > font.size(self.text[:length])[0]:
                    length += 1

                else:
                    short = False
                    break

            index = self.text.rfind(" ", start, length)

            if index == -1:
                break

            self.text = self.text[:index] + "\n" + self.text[index + 1:]

            self.height += height

            length = index + 1

    def draw(self, win):
        try:
            self.add_line_break()

            surface = pygame.Surface((100, self.height))
            surface.fill(self.background)

            y = 0

            for line in self.text.split("\n"):
                text_surface = font.render(line, True, self.colour)
                surface.blit(text_surface, (0, y))
                y += text_surface.get_height()

            win.blit(surface, (self.startx, self.starty))

            return self.height

        except:
            print("Couldn't Draw Clue")
