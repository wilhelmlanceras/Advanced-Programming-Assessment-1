# types
burgers = {
    "Beef": {"price": 9.0, "stock": 10},
    "Chicken": {"price": 8.0, "stock": 10},
    "Vegetarian": {"price": 10.0, "stock": 10}
}

# toppings
toppings = {
    "Cheese": 0.5,
    "Avocado": 1.0,
    "Grilled Onions": 0.3
}

# condiments
condiments = {
    "Ketchup": 0,
    "Mayonnaise": 0,
    "BBQ Sauce": 0
}

# sides
sides = {
    "Fries": 2.0,
    "Soft Drink": 1.5,
    "Salad": 2.0
}

# function
def choose_burger():
    print("\nChoose your burger:")
    for i, b in enumerate(burgers, start=1):
        print(f"{i}. {b} (${burgers[b]['price']}) - Stock: {burgers[b]['stock']}")
    choice = input("Enter number: ")
    try:
        choice = int(choice)
        burger_name = list(burgers.keys())[choice-1]
        if burgers[burger_name]["stock"] <= 0:
            print(f"Sorry, {burger_name} is out of stock!")
            return choose_burger()
        return burger_name
    except:
        print("Invalid input! Try again.")
        return choose_burger()

def choose_extras(options, title):
    print(f"\nChoose {title} (comma separated numbers, 0 for none):")
    for i, item in enumerate(options, start=1):
        print(f"{i}. {item} (${options[item]})")
    choice = input("Enter choice: ").split(",")
    selected = []
    for c in choice:
        try:
            c = int(c)
            if c == 0:
                continue
            item_name = list(options.keys())[c-1]
            selected.append(item_name)
        except:
            pass
    return selected

def calculate_total(burger, chosen_toppings, chosen_condiments, chosen_sides):
    total = burgers[burger]["price"]
    total += sum(toppings[t] for t in chosen_toppings)
    total += sum(condiments[c] for c in chosen_condiments)
    total += sum(sides[s] for s in chosen_sides)
    return total

# main function
def take_order():
    print("\nWelcome to Wilhelm's Food Place")
    
    burger = choose_burger()
    burgers[burger]["stock"] -= 1
    
    chosen_toppings = choose_extras(toppings, "toppings")
    chosen_condiments = choose_extras(condiments, "condiments")
    chosen_sides = choose_extras(sides, "sides")
    
    total = calculate_total(burger, chosen_toppings, chosen_condiments, chosen_sides)
    print(f"\nYour total is: ${total:.2f}")
    
    # handle payment
    while True:
        try:
            payment = float(input("Enter payment amount: $"))
            if payment < total:
                print(f"Not enough money! You need ${total:.2f}")
            else:
                change = payment - total
                break
        except:
            print("Enter a valid number.")
    
    # summary
    print("\nOrder Summary")
    print(f"Burger: {burger}")
    print("Toppings:", ", ".join(chosen_toppings) if chosen_toppings else "None")
    print("Condiments:", ", ".join(chosen_condiments) if chosen_condiments else "None")
    print("Sides:", ", ".join(chosen_sides) if chosen_sides else "None")
    print(f"Total paid: ${payment:.2f}")
    print(f"Change: ${change:.2f}")
    print("Thank you for your order!\n")

# loop
while True:
    take_order()
    again = input("Take another order? (y/n): ").lower()
    if again != "y":
        print("Closing Halal Burger Shack. See you!")
        break