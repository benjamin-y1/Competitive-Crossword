import random, os, puz

def choose_crossword():
    crosswords = "2025 mondays"
    a = random.choice(os.listdir(crosswords)) #randomly choose a crossword from the files (low chance for duplicates)
    crossword_path = os.path.join(crosswords, a)

    p = puz.read(crossword_path) #access crossword file
    numbering = p.clue_numbering() #get lists of clues, one for acrosses and one for downs

    grid = puz.Grid(p.fill, p.width, p.height)
    solution = puz.Grid(p.solution, p.width, p.height)

    grid_access = []
    answer_access = []

    for row in range(p.height): #put grid layout (black and white squares represented by "." and "-") and answers into lists for easier access later
        grid_access.append(''.join(grid.get_row(row)))
        answer_access.append(''.join(solution.get_row(row)))

    grid_numbers = [[0 for x in range(p.width)] for y in range(p.height)] #set up 2D list

    for clue in numbering.across: #put across and down numbers into a list
        if clue['num']:
            grid_numbers[clue['row']][clue['col']] = clue['num']

    for clue in numbering.down:
        if clue['num']:
            grid_numbers[clue['row']][clue['col']] = clue['num']

    across_locations = []
    down_locations = []

    for clue in numbering.across: #put the locations of the numbers (x and y coords) into another list
        if clue['num']:
            location = [clue['row'], clue['col']]

        across_locations.append(location)

    for clue in numbering.down:
        if clue['num']:
            location = [clue['row'], clue['col']]

        down_locations.append(location)

    locations = [across_locations, down_locations]

    across_clues = []
    down_clues = []

    for clue in numbering.across: #put the across and down clues into a list
        clue_info = [clue['num'], clue['clue']]
        across_clues.append(clue_info)

    for clue in numbering.down:
        clue_info = [clue['num'], clue['clue']]
        down_clues.append(clue_info)

    clues = [across_clues, down_clues]

    return p, grid_access, grid_numbers, answer_access, locations, clues, numbering, solution