from collections import Counter
from pathlib import Path

# Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
if __name__ == "__main__":
    nums = []
    with open(Path("day1/data/input"), "r") as f:
        for line in f:
            if not line:
                continue
            nums.append(int(line.strip()))
    print(nums, len(nums))
    c = Counter(nums)
    most_common = c.most_common()
    print(most_common[:5])
    top_three_prod = 1
    for i in range(3):
        # print(i)
        top_three_prod *= most_common[i][0]
    print(f"product of 3 most common ids: {top_three_prod}")
    bottom_three_prod = 1
    for num, occurences in most_common[-3:]:
        print(num, occurences)
        bottom_three_prod *= num

    print(f"product of 3 least commond ids: {bottom_three_prod}")
