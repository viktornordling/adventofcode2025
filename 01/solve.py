file = open("input.txt", "r")
lines = file.readlines()

dial = 50
counts = 0
for line in lines:
    first = line[0]
    num = int(line[1:])
    if first == 'L':
        dial -= num
    else:
        dial += num
    dial %= 100
    if dial == 0:
        counts += 1
print(counts)

dial = 50
clicks = 0
for line in lines:
    first = line[0]
    num = int(line[1:])
    old_dial = dial
    if first == 'L':
        for i in range(num):
            dial -= 1
            if dial == -1:
                dial = 99
            if dial == 0:
                clicks += 1
    else:
        for i in range(num):
            dial += 1
            if dial == 100:
                dial = 0
            if dial == 0:
                clicks += 1
print(clicks)
