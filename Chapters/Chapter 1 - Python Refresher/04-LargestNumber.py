# numbers
x = float(input("First number: "))
y = float(input("Second number: "))
z = float(input("Third number: "))

# biggest
if x > y:
    if x > z:
        print(x, "is the biggest!")
    else:
        print(z, "is the biggest!")
else:
    if y > z:
        print(y, "is the biggest!")
    else:
        print(z, "is the biggest!")