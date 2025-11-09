# input sides
s1 = float(input("Enter first side: "))
s2 = float(input("Enter second side: "))
s3 = float(input("Enter third side: "))

# check if it's a triangle
if s1 + s2 > s3 and s1 + s3 > s2 and s2 + s3 > s1:
    print("This is a valid triangle!")

    # classify it
    if s1 == s2 == s3:
        print("Equilateral – all sides are the same!")
    elif s1 == s2 or s1 == s3 or s2 == s3:
        print("Isosceles – two sides are the same!")
    else:
        print("Scalene – all sides are different!")
else:
    print("Not a triangle.")