# roygbv

file = open("input.txt")
# file = open("st.txt")

program = ""

sorted_program = []

def get_pos(charactor): #oygbvr
    match (charactor):
        case 'r':
            return 6
        case 'v':
            return 5
        case 'b':
            return 4
        case 'g':
            return 3
        case 'y':
            return 2
        case 'o':
            return 1


def insert_char(charactor):
    new_num = get_pos(charactor)
    pos = 0
    found = False
    for i in range(len(sorted_program)):
        num = get_pos(sorted_program[i])
        if (new_num >= num): # this means that we insert at the same char or one there after.
            pos = i
            found = True
            break

    if found:
        sorted_program.insert(pos, charactor)
    else:
        sorted_program.append(charactor)
            

            
           


def get_length_robots(program):
    total = 0
    last_instruction = 'r'
    for instruction in program:
        # print(instruction)
        last_num = get_num(last_instruction)
        num = get_num(instruction)

        if last_num < num:
            total += num - last_num
        elif last_num == num:
            total += 6
        elif last_num > num:
            total += (6 - last_num) + num

        last_instruction = instruction
    return total

def get_num(charactor):
    match (charactor):
        case 'r':
            return 1
        case 'o':
            return 2
        case 'y':
            return 3
        case 'g':
            return 4
        case 'b':
            return 5
        case 'v':
            return 6

for line in file.readlines():
    program = line.strip()
# print(program)

# build sorted array
for instruction in program:
    insert_char(instruction)

total = get_length_robots(program)
total_p2 = get_length_robots(''.join(sorted_program))


print("AOC Day 2 P1 Total: ",total)
print("AOC Day 2 P2 Total: ",total_p2)