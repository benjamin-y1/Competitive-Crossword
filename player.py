import pygame

#This is a basic cell, each object represents only the dimensions of the cells
#and not the physical cell itself, this is a very important fact that alows the code to run
class Cell:
    def __init__(self, value, colour, x, y, number): #the attributes of the cell represent all the informatoin required to draw the cell
        self.value = value #the value is the letter or the number within in the square of the cell
        self.colour = colour #the colour is the background colour, e.g. blue, yellow, white, black
        self.x = x #is the x coordinate of the top left corner
        self.y = y #is the y coordinate of the top left corner
        self.pos = (self.x, self.y) #a tuple with the x and y coordinate of the top left hand corner
        self.rect = "" #this is a temporary variable that will be used to store the rect of the cell to allow collision
        self.num_clicks = 0 #this stores how many times the user has clicked on the cell, this allows the program to know when to switch the direction to vertical or horizontal
        self.number = number #this is your code
        self.current_cell = [0, 0] #row, column

        self.mousedown = False #Jane added this it just a temp variable to detect when the mouse is down.

    def draw(self, win, font, corner_font): #this is like the update function, it redraws the cell everytime it is called and allows us to update the cells dimensions
        border = pygame.Surface((52, 52)) #this is the border of the cell, it is just a black surface behind the main surface
        border.fill((72, 72, 72)) #this makes it black

        surface = pygame.Surface((50, 50)) #this is the main surface of the cell
        surface.fill(self.colour) #this makes it the right colour

        text_surface = font.render(self.value, True, (0, 0, 0)) #this creates a text surface witht the text in it
        surface.blit(text_surface, (14, 23)) #this blits the text on to the main surface of the code

        if self.number: #This is your code
            text_surface = corner_font.render(str(self.number), True, (0, 0, 0))
            surface.blit(text_surface, (2, 0))

        border.blit(surface, (1, 1)) #this blits the main surface on to the border surface

        win.blit(border, self.pos) #this blits the surface on to the screen

    def check_if_highlighted(self): #this function checks to see if the cell has been clicked on or not
        rect = pygame.Rect(self.pos[0], self.pos[1], 50, 50) #this creats a temporary rect, it is very important that the rect has to be temp

        if pygame.mouse.get_pressed()[0]:
            if self.mousedown:
                return False

            self.mousedown = True

        else:
            self.mousedown = False
            return False

        if rect.collidepoint(pygame.mouse.get_pos()) and self.num_clicks == 0: #this code right here is a little buggy, it just returns the number of times the cell has been clicked
            self.num_clicks = 1
            return 1

        elif rect.collidepoint(pygame.mouse.get_pos()) and self.num_clicks == 1:
            self.num_clicks = 2
            return 2

        elif rect.collidepoint(pygame.mouse.get_pos()) and self.num_clicks == 2:
            self.num_clicks = 1
            return 1

        return False

    def highlight_line(self, win, font, corner_font): #this makes the cell blue then updates the board
        blue = (167, 216, 255)
        self.colour = blue
        self.draw(win, font, corner_font)

    def to_dict(self):
        return {
            "value": self.value,
            "colour": list(self.colour),
            "current_cell": self.current_cell
        }

    def load_from_dict(self, data):
        self.value = data["value"]
        self.colour = tuple(data["colour"])
        self.current_cell = data["current_cell"]

class Board: #this is the object of a board
    def __init__(self, height, width, start_x , grid_access, grid_numbers, grid_answers, locations): #the board is basically a list of cells
        self.cells = [[] for i in range(height)] #this is the collection of cells
        self.height = height #this is the number of cells vertically
        self.width = width #this is the number of cells horizontally
        self.start_x = start_x #this is the x coordinate of the top left cell
        self.start_y = 10 #this is the y corridnate
        self.grid_access = grid_access
        self.grid_numbers = grid_numbers
        self.grid_answers = grid_answers
        self.direction = "horizontal" #this is the direction of typing
        self.locations = locations
        self.current_cell = [0, 0]

        for i in range(self.height): #this creates the list of cells
            for j in range(self.width):
                if self.grid_access[i][j] == "-":
                    self.cells[i].append(Cell("", (255, 255, 255), self.start_x + j * 52, self.start_y + i * 52, grid_numbers[i][j]))
                else:
                    self.cells[i].append(Cell("", (0, 0, 0), self.start_x + j * 52, self.start_y + i * 52, grid_numbers[i][j]))

    def draw(self, win, font, corner_font): #this updates the board, by going through the board and redrawing ever cell
        for lines in range(self.height):
            for cells in range(self.width):
                self.cells[lines][cells].draw(win, font, corner_font)

    def whiten(self, win, font, corner_font): #this makes the board white
        for i in range(len(self.cells)):
            for j in range(len(self.cells[i])):
               if self.grid_access[i][j] == "-":
                    self.cells[i][j].colour = (255, 255, 255)
                    self.cells[i][j].draw(win, font, corner_font)

    def change_click_value(self, x): #this manages the amount clicks
        for i in range(len(self.cells)):
            for j in range(len(self.cells[i])):
               if self.grid_access[i][j] == "-":
                    self.cells[i][j].num_clicks = x

    def highlight(self, win, font, corner_font, row, column): #this makes the cell yellow then updates the board
        yellow = (253, 217, 3)
        self.cells[row][column].colour = yellow
        self.current_cell = [row, column]
        self.cells[row][column].draw(win, font, corner_font)

    def highlight_line_blue(self, row, column, win, font, corner_font):
        if self.direction == "horizontal":
            self.whiten(win, font, corner_font)

            for k in range(column, len(self.cells[row])):
                if self.grid_access[row][k] == "-":
                    self.cells[row][k].highlight_line(win, font, corner_font)

                elif self.grid_access[row][k] == ".":
                    break

            for k in range(0, column)[::-1]:
                if self.grid_access[row][k] == "-":
                    self.cells[row][k].highlight_line(win, font, corner_font)

                elif self.grid_access[row][k] == ".":
                    break

            self.highlight(win, font, corner_font, row, column)

        elif self.direction == "vertical":
            self.whiten(win, font, corner_font)

            for l in range(row, len(self.cells)):
                if self.grid_access[l][column] == "-":
                    self.cells[l][column].highlight_line(win, font, corner_font)

                elif self.grid_access[l][column] == ".":
                    break

            for l in range(0, row)[::-1]:
                if self.grid_access[l][column] == "-":
                    self.cells[l][column].highlight_line(win, font, corner_font)

                else:
                    break

            self.highlight(win, font, corner_font, row, column)

    def check_highlight(self, win, font, corner_font): #this checks if the cell should be higlighted than it highlightes it and then highliths the row or the column that the cell is in
        for i in range(len(self.cells)):
            for j in range(len(self.cells[i])):
                if self.grid_access[i][j] != "-":
                    continue

                temp = self.cells[i][j].check_if_highlighted() #this is the cell that is being highlighted

                if temp == 2: #this will swap the direction of the typing if needed
                    if self.direction == "horizontal":
                        self.direction = "vertical"
                    else:
                        self.direction = "horizontal"

                if temp:
                    if self.direction == "horizontal":
                        self.whiten(win, font, corner_font)

                        for k in range(j, len(self.cells[i])):
                           if self.grid_access[i][k] == "-":
                               self.cells[i][k].highlight_line(win, font, corner_font)

                           elif self.grid_access[i][k] == ".":
                               break

                        for k in range(0, j)[::-1]:
                           if self.grid_access[i][k] == "-":
                               self.cells[i][k].highlight_line(win, font, corner_font)

                           elif self.grid_access[i][k] == ".":
                               break

                        self.highlight(win, font, corner_font, i, j)

                    elif self.direction == "vertical":
                        self.whiten(win, font, corner_font)

                        for l in range(i, len(self.cells)):
                            if self.grid_access[l][j] == "-":
                                self.cells[l][j].highlight_line(win, font, corner_font)

                            elif self.grid_access[l][j] == ".":
                                break

                        for l in range(0, i)[::-1]:
                            if self.grid_access[l][j] == "-":
                                self.cells[l][j].highlight_line(win, font, corner_font)

                            elif self.grid_access[l][j] == ".":
                                break

                        self.highlight(win, font, corner_font, i, j)

        pygame.display.update()

    def press_tab(self, column, row, win, font, corner_font, shift): #set shift to true for shift tab keybind
        x = column
        y = row

        if self.direction == "vertical": #find the first cell in the currently selected fill
            zy = row

            for z in range(100000):
                if zy - z == 0:
                    y = zy - z
                    break

                if self.grid_access[zy - z - 1][x] == ".":
                    y = zy - z
                    break
        elif shift:
            zx = column

            for z in range(100000):
                if zx - z == 0:
                    x = zx - z
                    break

                if self.grid_access[y][zx - z - 1] == ".":
                    x = zx - z
                    break

        flag = False

        for i in range(100000):
            if shift:
                if x == 0:
                    if y == 0:
                        x = self.width - 1
                        y = self.height - 1

                        if self.direction == "horizontal":
                            self.direction = "vertical"
                        else:
                            self.direction = "horizontal"
                    else:
                        x = self.width - 1
                        y -= 1
                else:
                    x -= 1
            else:
                if x == self.width - 1:
                    if y == self.height - 1:
                        x = 0
                        y = 0

                        if self.direction == "horizontal":
                            self.direction = "vertical"
                        else:
                            self.direction = "horizontal"
                    else:
                        x = 0
                        y += 1
                else:
                    x += 1

            if self.direction == "horizontal" and [y, x] in self.locations[0]:
                for z in range(self.width - x):
                    if self.grid_access[y][x + z] == ".":
                        break

                    if not self.cells[y][x + z].value:
                        x = x + z
                        flag = True

                        break

                if flag:
                    break

            if self.direction == "vertical" and [y, x] in self.locations[1]:
                for z in range(self.height - y):
                    if self.grid_access[y + z][x] == ".":
                        break

                    if not self.cells[y + z][x].value:
                        y = y + z
                        flag = True

                        break

                if flag:
                    break

        self.whiten(win, font, corner_font)
        self.highlight(win, font, corner_font, y, x)
        self.highlight_line_blue(y, x, win, font, corner_font)

    def move_to_the_next(self, column, row, win, font, corner_font, letter):
        print(letter)
        if letter == "BACKSPACE":

            if column != (self.width - 1) and row != (self.height - 1):
                print(column, row, self.width - 1, self.height - 1)
                if self.grid_access[row][column + 1] == "." and self.direction == "horizontal" and self.cells[row][column].value != "":
                    self.cells[row][column].value = ""
                elif self.grid_access[row][column - 1] == "." and self.direction == "horizontal":
                    self.cells[row][column].value = ""

                elif self.grid_access[row + 1][column] == "." and self.direction == "vertical" and self.cells[row][column].value != "":
                    self.cells[row][column].value = ""
                elif self.grid_access[row - 1][column] == "." and self.direction == "vertical":
                    self.cells[row][column].value = ""

                elif self.direction == "horizontal":
                    self.cells[row][column - 1].value = ""

                    if column != 0:
                        self.cells[row][column].highlight_line(win, font, corner_font)

                        self.highlight(win, font, corner_font, row, column - 1)

                elif self.direction == "vertical":
                    self.cells[row - 1][column].value = ""
                    if row != 0:
                        self.cells[row][column].highlight_line(win, font, corner_font)

                        self.highlight(win, font, corner_font, row - 1, column)

            elif column == self.width - 1 and self.direction == "horizontal" and self.cells[row][column].value != "":
                self.cells[row][column].value = ""

            elif row == self.height - 1 and self.direction == "vertical" and self.cells[row][column].value != "":
                self.cells[row][column].value = ""

            elif self.direction == "horizontal":
                self.cells[row][column - 1].value = ""

                if column != 0:
                    self.cells[row][column].highlight_line(win, font, corner_font)

                    self.highlight(win, font, corner_font, row, column - 1)

            elif self.direction == "vertical":
                self.cells[row - 1][column].value = ""

                if row != 0:
                    self.cells[row][column].highlight_line(win, font, corner_font)

                    self.highlight(win, font, corner_font, row - 1, column)

        elif letter == "TAB" or letter == "RETURN":
            self.press_tab(column, row, win, font, corner_font, False)

        elif letter == "SHIFT TAB":
            self.press_tab(column, row, win, font, corner_font, True)
            print("shift tab is getting pressed wowwowoeooeowoiwowowwow")

        elif letter == "SPACE":
            pass

        elif letter == "UP":
            if self.direction == "horizontal":
                self.direction = "vertical"
                self.whiten(win, font, corner_font)
                self.highlight(win, font, corner_font, row, column)

                for i in range(row + 1, self.height):
                    if self.grid_access[i][column] == "-":
                        self.cells[i][column].highlight_line(win, font, corner_font)

                    elif self.grid_access[i][column] == ".":
                        break

                for j in range(0, row)[::-1]:
                    if self.grid_access[j][column] == "-":
                        self.cells[j][column].highlight_line(win, font, corner_font)

                    elif self.grid_access[j][column] == ".":
                        break

            else:
                if row == 0:
                    pass

                elif self.grid_access[row - 1][column] == "-":
                    self.highlight(win, font, corner_font, row - 1, column)
                    self.cells[row][column].highlight_line(win, font, corner_font)

                elif self.grid_access[row - 1][column] == ".":
                    for i in range(0, row)[::-1]:
                        if self.grid_access[i][column] == "-":
                            self.whiten(win, font, corner_font)
                            self.highlight(win, font, corner_font, i, column)

                            for j in range(0, i)[::-1]:
                                if self.grid_access[j][column] == "-":
                                    self.cells[j][column].highlight_line(win, font, corner_font)

                                elif self.grid_access[j][column] == ".":
                                    break

                            break

        elif letter == "DOWN":
            if self.direction == "horizontal":
                self.direction = "vertical"
                self.whiten(win, font, corner_font)
                self.highlight(win, font, corner_font, row, column)

                for i in range(row + 1, self.height):
                    if self.grid_access[i][column] == "-":
                        self.cells[i][column].highlight_line(win, font, corner_font)

                    elif self.grid_access[i][column] == ".":
                        break

                for j in range(0, row)[::-1]:
                    if self.grid_access[j][column] == "-":
                        self.cells[j][column].highlight_line(win, font, corner_font)

                    elif self.grid_access[j][column] == ".":
                        break

            else:
                if row + 1 == self.height:
                    pass

                elif self.grid_access[row + 1][column] == "-":
                    self.highlight(win, font, corner_font, row + 1, column)
                    self.cells[row][column].highlight_line(win, font, corner_font)

                elif self.grid_access[row + 1][column] == ".":
                    for i in range(row + 1, self.height):
                        if self.grid_access[i][column] == "-":
                            self.whiten(win, font, corner_font)
                            self.highlight(win, font, corner_font, i, column)

                            for j in range(i + 1, self.height):
                                if self.grid_access[j][column] == "-":
                                    self.cells[j][column].highlight_line(win, font, corner_font)

                                elif self.grid_access[j][column] == ".":
                                    break

                            break

        elif letter == "RIGHT":
            if self.direction == "vertical":
                self.direction = "horizontal"
                self.whiten(win, font, corner_font)
                self.highlight(win, font, corner_font, row, column)

                for i in range(column + 1, self.width):
                    if self.grid_access[row][i] == "-":
                        self.cells[row][i].highlight_line(win, font, corner_font)

                    elif self.grid_access[row][i] == ".":
                        break

                for j in range(0, column)[::-1]:
                    if self.grid_access[row][j] == "-":
                        self.cells[row][j].highlight_line(win, font, corner_font)

                    elif self.grid_access[row][j] == ".":
                        break

            else:
                if column + 1 == self.width:
                    pass

                elif self.grid_access[row][column + 1] == "-":
                    self.highlight(win, font, corner_font, row, column + 1)
                    self.cells[row][column].highlight_line(win, font, corner_font)

                elif self.grid_access[row][column + 1] == ".":
                    for i in range(column + 1, self.width):
                        if self.grid_access[row][i] == "-":
                            self.whiten(win, font, corner_font)
                            self.highlight(win, font, corner_font, row, i)

                            for j in range(i + 1, self.width):
                                if self.grid_access[row][j] == "-":
                                    self.cells[row][j].highlight_line(win, font, corner_font)

                                elif self.grid_access[row][j] == ".":
                                    break

                            break

        elif letter == "LEFT":
            if self.direction == "vertical":
                self.direction = "horizontal"
                self.whiten(win, font, corner_font)
                self.highlight(win, font, corner_font, row, column)

                for i in range(column + 1, self.width):
                    if self.grid_access[row][i] == "-":
                        self.cells[row][i].highlight_line(win, font, corner_font)

                    elif self.grid_access[row][i] == ".":
                        break

                for j in range(0, column)[::-1]:
                    if self.grid_access[row][j] == "-":
                        self.cells[row][j].highlight_line(win, font, corner_font)

                    elif self.grid_access[row][j] == ".":
                        break

            else:
                if column == 0:
                    pass

                elif self.grid_access[row][column - 1] == "-":
                    self.highlight(win, font, corner_font, row, column - 1)
                    self.cells[row][column].highlight_line(win, font, corner_font)


                elif self.grid_access[row][column - 1] == ".":
                    for i in range(0, column - 1)[::-1]:
                        if self.grid_access[row][i] == "-":
                            self.whiten(win, font, corner_font)
                            self.highlight(win, font, corner_font, row, i)

                            for j in range(0, i)[::-1]:
                                if self.grid_access[row][j] == "-":
                                    self.cells[row][j].highlight_line(win, font, corner_font)

                                elif self.grid_access[row][j] == ".":
                                    break

                            break

        else:
            self.cells[row][column].value = letter

            # if self.grid_access[row][column + 1] == "-" and self.direction == "horizontal":
            #     self.cells[row][column].highlight_line(win, font, corner_font)
            # elif self.grid_access[row + 1][column] == "-" and self.direction == "vertical":
            #     self.cells[row][column].highlight_line(win, font, corner_font)



            if self.direction == "horizontal":
                if column + 1 != self.width:
                    if self.grid_access[row][column + 1] == "-":
                        self.highlight(win, font, corner_font, row, column + 1)
                        self.cells[row][column].highlight_line(win, font, corner_font)

                    elif self.grid_access[row][column + 1] == ".":
                    # for i in range(len(self.cells[row])):
                    #     if self.cells[row][i].value == "" and self.grid_access[row][i] == "-":
                    #         self.cells[row][column].highlight_line(win, font, corner_font)
                    #         self.highlight(win, font, corner_font, row, i)
                    #     break
                        empty = (-1, -1)
                        for i in range(0, column)[::-1]:
                            if self.cells[row][i].value == "" and self.grid_access[row][i] == "-":
                                empty = (row, i)
                            if self.grid_access[row][i - 1] == "." or i == 0:
                                break
                        if empty != (-1, -1):
                            self.cells[row][column].highlight_line(win, font, corner_font)
                            self.highlight(win, font, corner_font, empty[0], empty[1])

                else:
                    empty = (-1, -1)
                    for i in range(0, column)[::-1]:
                        if self.cells[row][i].value == "" and self.grid_access[row][i] == "-":
                            empty = (row, i)
                        if self.grid_access[row][i - 1] == "." or i == 0:
                            break
                    if empty != (-1, -1):
                        self.cells[row][column].highlight_line(win, font, corner_font)
                        self.highlight(win, font, corner_font,empty[0], empty[1])

            elif self.direction == "vertical":
                if row + 1 != self.height:
                    if self.grid_access[row + 1][column] == "-":
                        self.highlight(win, font, corner_font, row + 1, column)
                        self.cells[row][column].highlight_line(win, font, corner_font)

                    elif self.grid_access[row + 1][column] == "." or row + 1 == self.height:
                        # for i in range(len(self.cells)):
                        #     if self.cells[i][column].value == "" and self.grid_access[i][column] == "-":
                        #         self.cells[row][column].highlight_line(win, font, corner_font)
                        #         self.highlight(win, font, corner_font, i, column)
                        #     break
                        empty = (-1, -1)
                        for i in range(0, row)[::-1]:
                            if self.cells[i][column].value == "" and self.grid_access[row][i] == "-":
                                empty = (i, column)
                            if self.grid_access[i - 1][column] == "." or i == 0:
                                break
                        if empty != (-1, -1):
                            self.cells[row][column].highlight_line(win, font, corner_font)
                            self.highlight(win, font, corner_font, empty[0], empty[1])
                else:
                    empty = (-1, -1)
                    for i in range(0, row)[::-1]:
                        if self.cells[i][column].value == "" and self.grid_access[row][i] == "-":
                            empty = (i, column)
                        if self.grid_access[i - 1][column] == "." or i == 0:
                            break
                    if empty != (-1, -1):
                        self.cells[row][column].highlight_line(win, font, corner_font)
                        self.highlight(win, font, corner_font, empty[0], empty[1])

    def find_clue(self):
        x = self.current_cell[1]
        y = self.current_cell[0]

        for i in range(100000): #on everyone soul i am NOT missing return statement on some paths so pycharm can stay a smelly bum bum
            if self.direction == "horizontal":
                if [y, x] in self.locations[0]:
                    return [y, x]
                else:
                    x -= 1

            elif self.direction == "vertical":
                if [y, x] in self.locations[1]:
                    return [y, x]
                else:
                    y -= 1

    def to_dict(self):
        return {
            "cells": [
                [cell.to_dict() for cell in row]
                for row in self.cells
            ]
        }

    def load_from_dict(self, data):
        if "cells" not in data:
            print("WARNING: no cells in update:", data)
            return

        for i in range(len(self.cells)):
            for j in range(len(self.cells[i])):
                self.cells[i][j].load_from_dict(data["cells"][i][j])
