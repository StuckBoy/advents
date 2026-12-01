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
    by_appearance = sorted(num_list, key=attrgetter('count'), reverse=True)
    first = by_appearance[0]
    second = by_appearance[1]
    third = by_appearance[2]
    print(first.value * second.value * third.value)