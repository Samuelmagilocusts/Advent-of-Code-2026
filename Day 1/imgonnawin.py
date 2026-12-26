import os


def find_max(max_quan_dict):
    max_key = 0
    max_quan = 0

    for key, value in max_quan_dict.items():
        if (max_quan < value):
            max_quan = value
            max_key = key
    return max_key

def find_min(min_quan_dict):
    min_key = 0
    min_quan = 10000000000

    for key, value in min_quan_dict.items():
        if (min_quan > value):
            min_quan = value
            min_key = key
    return min_key

def main():

    file = open("input.txt")

    lines = []

    for line in file.readlines():
        lines.append(int(line.strip()))

    max_quan_dict = {}
    min_quan_dict = {}

    for line in lines:
        # print(line, type(line))
        if (line in max_quan_dict.keys()):
            max_quan_dict[line] += 1
            min_quan_dict[line] += 1
        else:
            max_quan_dict[line] = 1
            min_quan_dict[line] = 1


    total = 1
    total_p2 = 1
    for _ in range(3):
        key = find_max(max_quan_dict)
        mkey = find_min(min_quan_dict)
        total *= key
        total_p2 *= mkey
        max_quan_dict.pop(key)
        min_quan_dict.pop(mkey)

    print("AOC Day 1 part A total: ", str(total))
    print("AOC Day 2 part A total: ", str(total_p2))





main()