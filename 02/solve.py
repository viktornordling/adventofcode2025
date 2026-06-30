import itertools

file = open("input.txt", "r")

lines = file.readlines()
line = lines[0]
parts = line.split(",")

ranges = []
for part in parts:
    range_parts = part.split("-")
    ranges.append((int(range_parts[0]), int(range_parts[1])))

sum = 0

for rang in ranges:
    start = rang[0]
    end = rang[1]
    # print(f"Checking range {start}-{end}")
    for i in range(start, end+1):
        # print(f"i = {i}")
        val = str(i)
        if len(val) % 2 != 0:
            continue
        h1 = val[0:len(val)//2]
        h2 = val[len(val) // 2:]
        if h1 == h2:
            # print(f"Val {val} is silly")
            sum += int(val)
            # print(f"sum: {sum}")

print(f"Part 1: {sum}")
sum = 0


def all_equal(vals):
    val_set = set()
    for val in vals:
        val_set.add(val)
        if len(val_set) > 1:
            return False
    return True

silly_vals = set()
for rang in ranges:
    start = rang[0]
    end = rang[1]
    # print(f"Checking range {start}-{end}")
    for i in range(start, end+1):
        # print(f"i = {i}")
        val = str(i)
        for j in range(1, len(val)):
            # print(f"j = {j}")
            if len(val) % j != 0:
                continue
            slices = itertools.batched(val, j)
            if all_equal(slices):
                # print(f"Val {val} is silly")
                silly_vals.add(int(val))


for val in silly_vals:
    sum += val
print(f"Part 2: {sum}")
