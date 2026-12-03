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


if __name__ == '__main__':
    # TESTS
    first_input = 'roygbv'
    second_input = 'vbgyor'
    third_input = 'vvvvvv'
    first_farmer = Robot()
    second_farmer = Robot()
    third_farmer = Robot()
    # for position in inputs:
    for position in first_input:
        first_farmer.move(position)
    for position in second_input:
        second_farmer.move(position)
    for position in third_input:
        third_farmer.move(position)
    print(first_farmer.distance)
    print(second_farmer.distance)
    print(third_farmer.distance)

    # Fetch the input
    data = open('input.txt', 'r')
    inputs = data.readline()
    farmer = Robot()
    for position in inputs:
        farmer.move(position)
    print(farmer.distance)
