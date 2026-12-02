def part1(file):
    ROAD = "roygbv"
    road_position = 0
    distance = 0
    first = True
    for char in file:
        # print(char)
        # res = traverse(ROAD, char,start)
        # print(res)
        # distance = res + distance 
        tmp_distance, road_position = traverse(ROAD, road_position, char, first)
        if first:
            first = False
        
        distance += tmp_distance

        
    # instructions = instructions[0].split("")
    return distance

def traverse(road, road_position, char, first):
    road[road_position]
    distance = 0
    # print("new " + char)
    run = True
    while run:
        # print(road[road_position])
        if first:
            first = False
        else:
            distance+=1
            
        if road[road_position] == char and distance > 0:
            run = False
            # print(distance)
        if road_position >= 5:
            road_position = 0
        else:
            road_position+=1
            
    return (distance, road_position)

        
def part2(file):
    """
    in order
    RVBGOY
    """
    char_count = {}
    for char in file:
        if char not in char_count:
            char_count[char] = 1
        else:
            char_count[char] = char_count[char]+1
    # print(items)
    order = ['r', 'v', 'b', 'g', 'y', 'o']

    sorted_data = dict(sorted(char_count.items(), key=lambda item: order.index(item[0])))
    # print(sorted_data)
    string = ""
    for char in sorted_data:
        string += char * sorted_data[char] 
    # print(string)
    res = part1(string)
    # print(res)
    return res