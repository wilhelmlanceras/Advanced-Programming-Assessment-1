# rows
rows = 5

# each row
for i in range(1, rows + 1):
    # numbers in row
    for j in range(1, i + 1):
        print(j, end=" ")
    # next line
    print()