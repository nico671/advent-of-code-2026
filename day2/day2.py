from collections import Counter
from pathlib import Path


def part_a(orders, instructions):
    curr_pos = "r"
    dist = 0
    for instruction in instructions:
        jump_length = 1
        while (jump_length + orders[curr_pos]) % 6 != orders[instruction]:
            jump_length += 1
        dist += jump_length
        curr_pos = instruction
    print(dist)


def part_b(orders, instructions):
    print(Counter(instructions))
    counts = dict(Counter(instructions))
    res = counts["r"] * 6
    counts["r"] = 0
    # print(counts, res)
    curr_pos = "r"
    while sum(counts.values()) > 0:
        longest_jump_to_char = None
        longest_jump_length = 1
        for char in counts:
            if counts[char] == 0:
                continue
            jump_length = 1
            while (jump_length + orders[curr_pos]) % 6 != orders[char]:
                jump_length += 1
            if jump_length >= longest_jump_length:
                longest_jump_length = jump_length
                longest_jump_to_char = char
        res += longest_jump_length
        counts[longest_jump_to_char] -= 1
        curr_pos = longest_jump_to_char
    print(res, counts)
    # return res


if __name__ == "__main__":
    orders = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    with open(Path("day2/input"), "r") as f:
        instructions = f.read().strip()

    # print(instructions)
    # print((1 - 5) % 6, (0 - 1) % 6, (2 - 1) % 6)
    part_a(orders, instructions)
    part_b(orders, instructions)
