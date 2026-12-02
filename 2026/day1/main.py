def part1(file):
    items = {}
    splitlines = file.splitlines()
    # print(splitlines)

    for row in splitlines:
        if row not in items:
            items[row] = 0
        else:
            items[row] = items[row]+1
    
    items = dict(sorted(items.items(), key=lambda x: x[1], reverse=True))
    items = dict(list(items.items())[:3])
    mult = 1
    for _, item in enumerate(list(items)):
        mult = mult * int(item)
    return mult


def part2(file):
    items = {}
    splitlines = file.splitlines()
    # print(splitlines)

    for row in splitlines:
        if row not in items:
            items[row] = 0
        else:
            items[row] = items[row]+1
    
    items = dict(sorted(items.items(), key=lambda x: x[1], reverse=True))
    items = dict(list(items.items())[len(items)-3:])
    mult = 1
    for _, item in enumerate(list(items)):
        mult = mult * int(item)
    return mult