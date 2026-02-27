# For loop

for i in range(5):
    print(i)

for i in range(1, 10, 2):  # start, stop, step
    print(i)


# while loop

count = 0
while count < 5:
    print(count)
    count += 1


# Loop Controls
for i in range(10):
    if i == 3:
        continue  # skip 3
    if i == 7:
        break  # stop at 7
    print(i)
