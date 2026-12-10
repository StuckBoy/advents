class Robot:
    position = 'r'
    distance = 0
    sequence = 'roygbv'

    def move(self, new_position):
        self.distance += self.calc_distance(new_position)
        self.position = new_position

    def calc_distance(self, new_position):
        # Find current position
        current_position = self.sequence.find(self.position)
        distance = 0
        steps = 0
        # Slice the sequence (Tracks where we're starting)
        remaining = self.sequence[current_position:]
        # Check if we need to "loop"
        if remaining.find(new_position) == -1:
            remaining += self.sequence
        #     steps += len(self.sequence) # Loop around
        for c in remaining:
            if c == new_position:
                distance = steps
                break
            else:
                steps += 1

        # distance = self.sequence.find(new_position, self.sequence.find(self.position))
        if distance > 0: # Typical behavior ('r' to 'y')
            return distance
        else: # Catches duplicates ('r' to 'r')
            return len(self.sequence) # Loop around

def optimize(movements):
    optimized_movements = []
    # Split on characters
    r_list = []
    o_list = []
    y_list = []
    g_list = []
    b_list = []
    v_list = []
    for movement in movements:
        if movement == 'r':
            r_list.append(movement)
        elif movement == 'o':
            o_list.append(movement)
        elif movement == 'y':
            y_list.append(movement)
        elif movement == 'g':
            g_list.append(movement)
        elif movement == 'b':
            b_list.append(movement)
        elif movement == 'v':
            v_list.append(movement)
    for r_move in r_list:
        optimized_movements.append(r_move)
    for v_move in v_list:
        optimized_movements.append(v_move)
    for b_move in b_list:
        optimized_movements.append(b_move)
    for g_move in g_list:
        optimized_movements.append(g_move)
    for y_move in y_list:
        optimized_movements.append(y_move)
    for o_move in o_list:
        optimized_movements.append(o_move)
    return optimized_movements

if __name__ == '__main__':
    # TESTS
    first_input = list('vrvbvg')
    second_input = list('groovyyoyo')
    third_input = list('roygbvroygbvroygbv')
    first_farmer = Robot()
    second_farmer = Robot()
    third_farmer = Robot()
    # for position in inputs:
    for position in optimize(first_input):
        first_farmer.move(position)
    for position in optimize(second_input):
        second_farmer.move(position)
    for position in optimize(third_input):
        third_farmer.move(position)
    print(first_farmer.distance)
    print(second_farmer.distance)
    print(third_farmer.distance)

    # Fetch the input
    data = open('input.txt', 'r')
    inputs = data.readline()
    split_inputs = list(inputs)
    farmer = Robot()
    for position in optimize(inputs):
        farmer.move(position)
    print(farmer.distance)
