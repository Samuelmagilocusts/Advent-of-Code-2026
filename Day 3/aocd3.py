


def main():

    file = open("test1.txt")


    grid = []

    for line in file.readlines():
        grid.append(list(line.strip))

    find_all_squares(grid)
class pair:
    x = 0
    y = 0

exists = {}

def check_coords_square(grid, p, H, W):
    grid_l = len(grid)
    grid_w = len(grid[0])

    if ((grid_w - p.x) <= W): # right
        if (grid_l - p.y) >= H: # down
            if grid[p.y][p.x + W] == '#' and grid[p.y + H][p.x + W] == '#' and grid[p.y + H][p.x] == '#': 
                # put in dict check if exists.
                key = [p.y, p.x+W, p.y+H, p.x+W, p.y+H, p.x]

        if (p.y >= H): # up
            pass

    if (p.x >= W): # left
        if (grid_l - p.y) <= H: # down
            pass

        if (p.y >= H): # up
            pass
        


def find_all_squares(grid):

    for row_pos in range(grid):
        for col_pos in range(grid[row_pos]):
            if grid[row_pos][col_pos] == '#':
                check 


main()