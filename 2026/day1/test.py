
from main import part1, part2


def get_file(filepath: str) -> str:
    try:
        with open(filepath, "r") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def part_1_test_example_1():
    file = get_file("example.txt")
    expected = 186276
    result = part1(file)

    if result == expected:
        print(f"PASSED: part 1 returned {result}")
    else:
        print(f"FAILED: part 1 returned {result} instead of {expected}")


def part_1_test_real_input():
    file = get_file("input.txt")
    result = part1(file)
    print(f"Part 1 returned {result}")


def part_2_test_example_1():
    file = get_file("example.txt")
    expected = 193050
    result = part2(file)

    if result == expected:
        print(f"PASSED: part 2 returned {result}")
    else:
        print(f"FAILED: part 2 returned {result} instead of {expected}")


def part_2_test_real_input():
    file = get_file("input.txt")
    result = part2(file)
    print(f"Part 2 returned {result}")




if __name__ == "__main__":
    part_1_test_example_1()
    # part_1_test_example_2()
    part_1_test_real_input()

    part_2_test_example_1()
    # part_2_test_example_2()
    part_2_test_real_input()

