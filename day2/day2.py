def calculating_route(data):
    waypoints = "roygbv"
    route = 0
    data = "r" + data
    for i in range(len(data)-1):
        point2 = waypoints.index(data[i])
        point1 = waypoints.index(data[i+1])
        if point1 <= point2:
            route += 6-(point2-point1)
        else:
            route += point1 - point2
    return route

data = open("C:/Workspace/Python/advent-of-code-2026/day2/data2.txt").read()


#part one
print(calculating_route(data))
#part two
data_list = list(data)
keys = "rvbgyo"
data_list.sort(key = keys.index)
data=""
for x in data_list:
    data+=x
print(calculating_route(data))

