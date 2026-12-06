data = open("C:/Workspace/Python/advent-of-code-2026/day3/data3.txt").read().split() 

#part_one
def count_squares(data):
    number_of_squares = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "#":
                for k in range(1,min(len(data)-i, len(data[i])-j)):
                    if data[i][j+k] == data[i+k][j] == data[i+k][j+k] == "#":
                        number_of_squares += 1
    return number_of_squares

#part_two
def count_squares_rotated(data):
    number_of_squares = 0
    for i in range(len(data)):
        for j in range(len(data[0])):
            if data[i][j] == "#":
                for a in range(1,min(len(data)-1-i,len(data[i])-j-1)+1):
                    for b in range(0,min(j,len(data[i])-i-1-a)+1):
                        if data[i+a][j-b] == data[i+b][j+a] == data[i+a+b][j-b+a] == "#":
                            number_of_squares += 1
    return number_of_squares

print(f"part one: {count_squares(data)}")
print(f"part two: {count_squares_rotated(data)}")
