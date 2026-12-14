import re

grid = {}

if __name__ == '__main__':
    # Prepare the "grid"
    for horiz in range(1000):
        for vert in range(1000):
            grid[(horiz,vert)] = -1

    # Fetch the input
    data = open('input.txt', 'r')
    inputs = data.readlines()

    # Iterate over the commands
    for command in inputs:
        action_count = 0
        """
        Tracks the amount of actions taken.
        """
        coords_count = 0
        """
        Tracks the coordinate step
        """
        # Determine action for this line
        actions = re.search(r'(turn on|turn off|toggle)', command)
        # Extract coordinates from the line
        coords = re.findall(r'\d{1,3}', command)

        # Process action on coordinates
        if actions[action_count] == 'turn on': # Set to "On"
            for horiz_pos in range(int(coords[coords_count]), int(coords[coords_count+2])+1):
                for vert_pos in range(int(coords[coords_count+1]), int(coords[coords_count+3])+1):
                    grid[(horiz_pos,vert_pos)] = 1
        elif actions[action_count] == 'turn off': # Set to "Off"
            for horiz_pos in range(int(coords[coords_count]), int(coords[coords_count+2])+1):
                for vert_pos in range(int(coords[coords_count+1]), int(coords[coords_count+3])+1):
                    grid[(horiz_pos,vert_pos)] = -1
        else: # Invert the current value
            for horiz_pos in range(int(coords[coords_count]), int(coords[coords_count+2])+1):
                for vert_pos in range(int(coords[coords_count+1]), int(coords[coords_count+3])+1):
                    grid[(horiz_pos, vert_pos)] = grid[(horiz_pos, vert_pos)] * -1
        action_count += 1
        coords_count += 4
    lit = 0
    for pos in grid.items():
        if pos[1] > 0:
            lit += 1
    print(lit)


