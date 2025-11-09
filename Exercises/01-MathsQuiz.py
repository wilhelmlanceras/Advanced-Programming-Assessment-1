import random

# show difficulty
def displayMenu():
    print("\nDIFFICULTY LEVEL")
    print(" 1. Easy")
    print(" 2. Moderate")
    print(" 3. Advanced")
    while True:
        try:
            level = int(input("Choose difficulty (1-3): "))
            if level in [1, 2, 3]:
                return level
            else:
                print("Enter 1, 2, or 3 only.")
        except ValueError:
            print("Invalid input. Must be a number.")

# random number based on difficulty
def randomInt(level):
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)

# randomly choose + or -
def decideOperation():
    return random.choice(['+', '-'])

# question and get user's answer
def showQuestion(num1, num2, op):
    question = f"{num1} {op} {num2} = "
    while True:
        try:
            answer = int(input(question))
            return answer
        except ValueError:
            print("Enter a valid number.")

# final score and grade
def displayResults(score):
    print("\nQUIZ RESULTS")
    print(f"Final score: {score}/100")

    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"

    print(f"Rank: {grade}")

# main logic
def playQuiz():
    level = displayMenu()
    score = 0
    total_questions = 10

    print("\nLet's start!\n")

    for i in range(1, total_questions + 1):
        num1 = randomInt(level)
        num2 = randomInt(level)
        op = decideOperation()

        if op == '+':
            correct_answer = num1 + num2
        else:
            correct_answer = num1 - num2

        print(f"Question {i} of {total_questions}:")

        first_try = showQuestion(num1, num2, op)
        if first_try == correct_answer:
            print("✅ Correct!")
            score += 10
        else:
            print("❌ Wrong! Second attempt:")
            second_try = showQuestion(num1, num2, op)
            if second_try == correct_answer:
                print("✅ Correct!")
                score += 5
            else:
                print("❌ Wrong!")

        print("--------------------")

    displayResults(score)

# main program
def main():
    print("\nWELCOME TO THE MATHS QUIZ")
    while True:
        playQuiz()
        again = input("\nPlay again? (y/n): ").lower()
        if again != 'y':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()