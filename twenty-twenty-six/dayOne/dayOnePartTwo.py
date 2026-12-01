from operator import attrgetter

class ID:
    def __init__(self, value, count):
        self.value = value
        self.count = count

if __name__ == '__main__':
    # Fetch the input
    data = open('input.txt', 'r')
    inputs = data.readlines()
    num_dict = {}
    # Count the encounters
    for line in inputs:
        stripped = int(line.strip('\n'))
        if num_dict.get(stripped) is not None:
            num_dict[stripped] += num_dict[stripped] + 1
        else:
            num_dict[stripped] = 1
    # Check the final count
    num_list = []
    for key, value in num_dict.items():
        entry = ID(key, value)
        num_list.append(entry)
    by_least_appearance = sorted(num_list, key=attrgetter('count'))
    last = by_least_appearance[0]
    second_last = by_least_appearance[1]
    third_last = by_least_appearance[2]
    print(last.value * second_last.value * third_last.value)
