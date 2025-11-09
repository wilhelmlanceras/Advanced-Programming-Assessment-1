import math

# square area
def area_square():
    side = float(input("Enter side length of the square: "))
    print("Area of square:", side * side)

# circle area
def area_circle():
    radius = float(input("Enter radius of the circle: "))
    print("Area of circle:", math.pi * radius * radius)

# triangle area
def area_triangle():
    base = float(input("Enter base of the triangle: "))
    height = float(input("Enter height of the triangle: "))
    print("Area of triangle:", 0.5 * base * height)

# menu
print("Choose an option:")
print("1: Area of Square")
print("2: Area of Circle")
print("3: Area of Triangle")

choice = input("Enter your choice (1/2/3): ")

if choice == "1":
    area_square()
elif choice == "2":
    area_circle()
elif choice == "3":
    area_triangle()
else:
    print("Invalid choice!")