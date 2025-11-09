# loop from 1 to 100
for i in range(1, 101):
    # skip odd numbers
    if i % 2 != 0:
        continue
    # print even numbers
    print(i)