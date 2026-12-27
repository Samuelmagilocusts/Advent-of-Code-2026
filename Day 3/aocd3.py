



class pair(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y

exists: dict[str, bool] = {}

def oriant_rect(corners: list[pair]): # clockwise
    out: str = ""

    temp_corner: pair = corners[0]
    for corner in corners: # find top left corner
        if (temp_corner.y >= corner.y and temp_corner.x >= corner.x):
            temp_corner = corner
    out = str(temp_corner.x) + "," + str(temp_corner.y)

    for corner in corners: # find top right corner
        if (temp_corner.y >= corner.y and temp_corner.x <= corner.x):
            temp_corner = corner
    out += ";" + str(temp_corner.x) + "," + str(temp_corner.y)

    for corner in corners: # find bottom left corner
        if (temp_corner.y <= corner.y and temp_corner.x >= corner.x):
            temp_corner = corner
    out += ";" + str(temp_corner.x) + "," + str(temp_corner.y)

    for corner in corners: # find bottom right corner
        if (temp_corner.y <= corner.y and temp_corner.x <= corner.x):
            temp_corner = corner
    out += ";" + str(temp_corner.x) + "," + str(temp_corner.y)

    return str(out)

def check_coords_square(grid, p, H, W):
    grid_l = len(grid)
    grid_w = len(grid[0])

    if (H == 0 or W == 0 or H != W):
        return

    if ((grid_w - p.x) > W): # right
        if (grid_l - p.y) > H: # down  # noqa: SIM102
            if ((grid[p.y][p.x + W] == '#') and (grid[p.y + H][p.x + W] == '#') and (grid[p.y + H][p.x] == '#')): 
                # put in dict check if exists.
                key = oriant_rect([pair(p.y, p.x), pair(p.y, p.x + W), pair(p.y + H, p.x + W), pair(p.y + H, p.x)])
                if key not in exists:
                    exists[key] = True

        if (p.y >= H): # up  # noqa: SIM102
            if grid[p.y - H][p.x + W] == '#' and grid[p.y - H][p.x] == '#' and grid[p.y][p.x + W] == '#':
                key = oriant_rect([pair(p.y, p.x), pair(p.y - H, p.x + W), pair(p.y - H, p.x), pair(p.y, p.x + W)])
                if key not in exists:
                    exists[key] = True

    if (p.x >= W): # left
        if (grid_l - p.y) > H: # down  # noqa: SIM102
            if grid[p.y][p.x - W] == '#' and grid[p.y + H][p.x - W] == '#' and grid[p.y + H][p.x] == '#':
                key = oriant_rect([pair(p.y, p.x), pair(p.y, p.x - W), pair(p.y + H, p.x - W), pair(p.y + H, p.x)])
                if key not in exists:
                    exists[key] = True

        if (p.y >= H): # up  # noqa: SIM102
            if grid[p.y - H][p.x - W] == '#' and grid[p.y - H][p.x] == '#' and grid[p.y][p.x - W] == '#':
                key = oriant_rect([pair(p.y, p.x), pair(p.y - H, p.x - W), pair(p.y - H, p.x), pair(p.y, p.x - W)])
                if key not in exists:
                    exists[key] = True
        

def find_all_squares(grid):

    for row_pos in range(len(grid)):
        for col_pos in range(len(grid[row_pos])):
            if grid[row_pos][col_pos] == '#':
                for y in range(len(grid)):
                    for x in range(len(grid[y])):
                        if y == row_pos and x == col_pos:
                            continue
                        elif grid[y][x] == '#':
                            check_coords_square(grid, pair(x, y), abs(y - row_pos), abs(x - col_pos))

def print_all_squares(width: int, height: int):
    for i, key in enumerate(exists):
        print("Square ", i, " : ", key)
        print_array = [['.' for _ in range(width)] for _ in range(height)]
        for lkey in key.split(';'):
            x, y = map(int, lkey.split(','))
            print_array[y][x] = '#'
        for row in print_array:
            print(''.join(row))
        print("\n\n============\n\n")

def main():

    # file = open("test1.txt")
    # file = open("test2.txt")
    file = open("input.txt")


    grid = []

    for line in file.readlines():
        grid.append(list(line.strip()))

    find_all_squares(grid)

    # print_all_squares(len(grid[0]), len(grid))

    print("AOC Day 3 Part 1 Total: ",len(exists))

main()