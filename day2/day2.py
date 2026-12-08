from pathlib import Path


def part_a(orders, instructions):
    curr_pos = "r"
    dist = 0
    for instruction in instructions:
        if instruction not in orders:
            continue
        jump_length = 1
        while (jump_length + orders[curr_pos]) % 6 != orders[instruction]:
            jump_length += 1
        dist += jump_length
        curr_pos = instruction
    print(dist)


if __name__ == "__main__":
    orders = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    with open(Path("day2/input"), "r") as f:
        instructions = f.read()

    print(instructions)
    # print((1 - 5) % 6, (0 - 1) % 6, (2 - 1) % 6)
    part_a(orders, instructions)
