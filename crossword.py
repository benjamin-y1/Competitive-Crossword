import random, os, puz

def choose_crossword():
    crosswords = "2025 mondays"
    a = random.choice(os.listdir(crosswords))
    crossword_path = os.path.join(crosswords, a)

    p = puz.read(crossword_path)
    numbering = p.clue_numbering()

    grid = puz.Grid(p.fill, p.width, p.height)
    solution = puz.Grid(p.solution, p.width, p.height)

    grid_access = []
    answer_access = []

    for row in range(p.height):
        grid_access.append(''.join(grid.get_row(row)))
        answer_access.append(''.join(solution.get_row(row)))

    grid_numbers = [[0 for x in range(p.width)] for y in range(p.height)]

    for clue in numbering.across:
        if clue['num']:
            grid_numbers[clue['row']][clue['col']] = clue['num']

    for clue in numbering.down:
        if clue['num']:
            grid_numbers[clue['row']][clue['col']] = clue['num']

    print(grid_access)

    across_locations = []
    down_locations = []

    for clue in numbering.across:
        if clue['num']:
            location = [clue['row'], clue['col']]

        across_locations.append(location)

    for clue in numbering.down:
        if clue['num']:
            location = [clue['row'], clue['col']]

        down_locations.append(location)

    print(across_locations)
    print(down_locations)

    locations = [across_locations, down_locations]

    print(locations)

    across_clues = []
    down_clues = []

    for clue in numbering.across:
        answer = solution.get_string_for_clue(clue)

        clue_info = [clue['num'], clue['clue']]

        across_clues.append(clue_info)

    for clue in numbering.down:
        answer = solution.get_string_for_clue(clue)

        clue_info = [clue['num'], clue['clue']]

        down_clues.append(clue_info)

    clues = [across_clues, down_clues]

    print(clues)

    return p, grid_access, grid_numbers, answer_access, locations, clues, numbering, solution

def temp_check(board, numbering, solution):
    corrects = 0

    for fill in numbering.across:
        answer = solution.get_string_for_clue(fill)

        grid_answer = "".join(board.cells[fill['row']][fill['col'] + x].value for x in range(fill['len']))

        if answer == grid_answer:
            # print(f"{answer} <---- wow right word")
            corrects += 1

    for fill in numbering.down:
        answer = solution.get_string_for_clue(fill)

        grid_answer = "".join(board.cells[fill['row'] + x][fill['col']].value for x in range(fill['len']))

        if answer == grid_answer:
            i = 1 #delete later
            # print(f"{answer} <---- wow right word")

    if corrects == len(numbering.across):
        print("wow crossword done")
        return True
    else:
        return False