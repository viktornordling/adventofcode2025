file = open("input.txt", "r")

lines = file.readlines()
total = 0


# for line in lines:
#     line = line.strip()
#     print(line)
#
#     highest = (-1, -1)
#     second_highest = (-1, -1)
#
#     for idx, num in enumerate(line):
#         n = int(num)
#         if n > highest[0]:
#             highest = (n, idx)
#
#     for idx, num in enumerate(line):
#         if idx == highest[1]:
#             continue
#         n = int(num)
#         if n > second_highest[0]:
#             second_highest = (n, idx)
#
#     if highest[1] == len(line) - 1:
#         print("highest is at end of line")
#         highest = second_highest
#         second_highest = (-1, -1)
#
#     second_highest = (-1, -1)
#
#     idx = highest[1] + 1
#     while idx < len(line):
#         num = int(line[idx])
#         n = int(num)
#         if n > second_highest[0]:
#             second_highest = (n, idx)
#         idx += 1
#
#
#     print(f"highest = {highest}, second_highest = {second_highest}")
#     max = int(f"{highest[0]}{second_highest[0]}")
#     print(f"max = {max}")
#     print()
#     total += max


print("Part 1: ", total)


def find_max_digit_with_x_digits_after(digits, start, digits_after):
    idx = start
    highest = -1
    highest_idx = -1
    while idx < len(digits) - digits_after:
        num = int(digits[idx])
        n = int(num)
        if n > highest:
            highest = n
            highest_idx = idx
        idx += 1
    return highest, highest_idx

total = 0

for line in lines:
    line = line.strip()
    digs = []
    dig_idx = (0, -1)
    for i in range(11, -1, -1):
        dig_idx = find_max_digit_with_x_digits_after(line, dig_idx[1] + 1, i)
        print(dig_idx)
        digs.append(str(dig_idx[0]))
    print(str.join("", digs))
    total += int("".join(digs))

print("Part 2: ", total)
