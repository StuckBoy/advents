def walking_north(direction):
    return direction == 0

def walking_east(direction):
    return direction == 90 or direction == -270

def walking_south(direction):
    return direction == 180 or direction == -180

def walking_west(direction):
    return direction == 270 or direction == -90

def check_garmin(city, pos_x, pos_y):
    if (pos_x, pos_y) in city:
        print('I RECOGNIZE THIS PLACE')
        # Check distance
        print(abs(pos_x) + abs(pos_y))
        exit() # Stop checking
    else:
        # Log resulting position
        city.append((pos_x, pos_y))

if __name__ == '__main__':
    # Test Cases
    # inputs = ['R8','R4','R4', 'R8']

    # Fetch the input
    data = open('input.txt', 'r')
    inputs = data.read().split(', ')

    # Start facing North
    curr_direction = 0
    # Start at position (0,0)
    curr_position_x = 0
    curr_position_y = 0
    city = [(0,0)]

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
            for x in range(0, steps):
                curr_position_y += 1
                check_garmin(city, curr_position_x, curr_position_y)
        elif walking_east(curr_direction): # Increment X
            for x in range(0, steps):
                curr_position_x += 1
                check_garmin(city, curr_position_x, curr_position_y)
        elif walking_south(curr_direction): # Decrement Y
            for x in range(0, steps):
                curr_position_y -= 1
                check_garmin(city, curr_position_x, curr_position_y)
        elif walking_west(curr_direction): # Decrement X
            for x in range(0, steps):
                curr_position_x -= 1
                check_garmin(city, curr_position_x, curr_position_y)
        else:
            print('I have no idea where you\'re going.')