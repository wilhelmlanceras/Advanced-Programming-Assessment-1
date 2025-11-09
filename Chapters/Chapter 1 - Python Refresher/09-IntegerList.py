# list
numbers = [2, 16, 6, 4, 17, 7, 5, 1, 24, 8]

# print numbers
for n in numbers:
    print(n)

# max and min
print("Highest:", max(numbers))
print("Lowest:", min(numbers))

# sort up
numbers.sort()
print("Ascending:", numbers)

# sort down
numbers.sort(reverse=True)
print("Descending:", numbers)

# add two numbers
numbers.append(11)
numbers.append(17)
print("After adding:", numbers)