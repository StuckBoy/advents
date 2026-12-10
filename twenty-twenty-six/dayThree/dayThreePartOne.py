def build_forest(data):
    built_forest = []
    for line in data:
        tree_row = []
        for character in list(line):
            tree_row.append(character)
        built_forest.append(tree_row)
    return built_forest

def scan_for_trees(target_forest):
    square_count = 0
    x = 0
    for row in target_forest:
        y = 0
        for character in list(row):
            if character == "#":
                square_count += check_for_squares(target_forest, x, y)
            y += 1
        x += 1
    return square_count

def check_for_squares(current_forest, pos_x, pos_y):
    found_squares = 0
    # Starting with immediate neighbors (x+1,y+1), check for the presence of 3
    # accompanying squares. Stop when the bounds of the grid are found in either
    # direction.

    forest_size = len(current_forest)-1 # The bounds of our search
    # Avoid checking if we're looking beyond the bounds
    if (pos_x < forest_size) or (pos_y < forest_size):
        offset = 0
        # Begin search
        while offset < forest_size and offset+1 <= forest_size:
            # Only check if we can remain in bounds
            if pos_x < forest_size and pos_y+offset+1 <= forest_size:
                if current_forest[pos_x][pos_y+offset+1] == "#": # Potential found, now check down
                   # Now check the inverse position
                   if pos_x+offset+1 <= forest_size and current_forest[pos_x+offset+1][pos_y] == "#":
                       # Now check the double inverse
                       if current_forest[pos_x+offset+1][pos_y+offset+1] == "#":
                           found_squares += 1
            offset += 1
    return found_squares

if __name__ == '__main__':
    # Base Case
    base_data = open('singles/one.txt', 'r')
    inputs = base_data.read().split('\n')
    forest = build_forest(inputs)
    # Scan for Trees
    squares = scan_for_trees(forest)
    print(squares)

    # Toughest One
    one_data = open('singles/four.txt', 'r')
    inputs = one_data.read().split('\n')
    forest = build_forest(inputs)
    # Scan for Trees
    squares = scan_for_trees(forest)
    print(squares)

    # Two
    two_data = open('doubles/one.txt', 'r')
    inputs = two_data.read().split('\n')
    forest = build_forest(inputs)
    # Scan for Trees
    squares = scan_for_trees(forest)
    print(squares)

    # Blackout
    blackout_data = open('blackout.txt', 'r')
    inputs = blackout_data.read().split('\n')
    forest = build_forest(inputs)
    # Scan for Trees
    squares = scan_for_trees(forest)
    print(squares)

    # Real Input
    data = open('input.txt', 'r')
    inputs = data.read().split('\n')
    forest = build_forest(inputs)
    # # Scan for Trees
    squares = scan_for_trees(forest)
    print(squares)