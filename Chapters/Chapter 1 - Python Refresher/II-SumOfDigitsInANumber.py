# ask number
num = input("Enter a number: ")

# sum digits
total = 0
for digit in num:
    total += int(digit)

# show result
print("Sum of digits:", total)