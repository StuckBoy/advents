def walking_north(direction):
    return direction == 0

def walking_east(direction):
    return direction == 90 or direction == -270

def walking_south(direction):
    return direction == 180 or direction == -180

def walking_west(direction):
    return direction == 270 or direction == -90

if __name__ == '__main__':
    # Test Cases
    # inputs = ['R2','L3']
    # inputs = ['R2','R2','R2']
    # inputs = ['R5','L5','R5', 'R3']

    # Fetch the input
    data = open('input.txt', 'r')
    inputs = data.read().split(', ')

    # Start facing North
    curr_direction = 0
    # Start at position (0,0)
    curr_position_x = 0
    curr_position_y = 0
    city = []

    # Process Directions
    for movement in inputs:
        # Rotate
        if movement[0] == 'L': # Turn Left
            curr_direction -= 90
        elif movement[0] == 'R':
            curr_direction += 90
        else:
            print('What direction is that?')
        # Clamp direction
        if curr_direction == 360 or curr_direction == -360:
            curr_direction = 0
        # Walk
        steps = int(movement[1:])
        if walking_north(curr_direction): # Increment Y
            curr_position_y += steps
        elif walking_east(curr_direction): # Increment X
            curr_position_x += steps
        elif walking_south(curr_direction): # Decrement Y
            curr_position_y -= steps
        elif walking_west(curr_direction): # Decrement X
            # Decrement X
            curr_position_x -= steps
        else:
            print('I have no idea where you\'re going.')
        # Log resulting position
        city.append((curr_position_x, curr_position_y))

    # Check distance
    print(abs(int(city[-1][0])) + abs(int(city[-1][1])))
