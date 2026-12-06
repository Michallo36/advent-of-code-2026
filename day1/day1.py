data = open("C:/Workspace/Python/advent-of-code-2026/day1/data1.txt").read().splitlines()
appearance = {}

for i in data:
    if i in appearance:
        appearance[i] += 1
    else:
        appearance[i] = 1

appearance = {k: v for k, v in sorted(appearance.items(),key = lambda x: x[1],reverse=True)}
numbers = [int(x) for x in list(appearance.keys())]
#part one
print(numbers[0]*numbers[1]*numbers[2])
#part two
numbers = numbers[::-1]
print(numbers[0]*numbers[1]*numbers[2])
