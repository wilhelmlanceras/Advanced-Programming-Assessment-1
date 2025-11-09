# multiplication tables 1-10
for i in range(1, 11):
    print("Multiplication table of:", i)
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print()