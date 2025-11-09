import random

# load jokes txt
def wilhelm_load_jokes(filename="02-Jokes.txt"):
    jokes = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if "?" in line:
                    setup, punchline = line.split("?", 1)
                    jokes.append((setup.strip() + "?", punchline.strip()))
    except FileNotFoundError:
        print(f"Error: Could not find {filename}. Make sure it's in the same folder.")
    return jokes

# shuffle jokes
def wilhelm_shuffle_jokes(joke_list):
    temp_list = joke_list[:]
    random.shuffle(temp_list)
    return temp_list

# function
def wilhelm_tell_joke(remaining_jokes):
    if not remaining_jokes:
        print("All jokes told! Reshuffling...")
        return False
    setup, punchline = remaining_jokes.pop()
    print(setup)
    input("Alexa says: Press Enter for the punchline...")
    print(punchline + "\n")
    return True

# main loop
def wilhelm_main_loop():
    print("\nWelcome to 'Alexa tell me a Joke'!")
    print("Type 1 for a joke, 0 to quit.")

    all_jokes = wilhelm_load_jokes()
    if not all_jokes:
        print("No jokes available. Exiting program.")
        return

    remaining_jokes = wilhelm_shuffle_jokes(all_jokes)

    while True:
        user_input = input("Your choice: ").strip()
        print()
        if user_input == "0":
            print("Goodbye! I hope you smiled today :)!")
            break
        elif user_input == "1":
            if not wilhelm_tell_joke(remaining_jokes):
                remaining_jokes = wilhelm_shuffle_jokes(all_jokes)
        else:
            print("Please type 1 for a joke or 0 to quit.")

if __name__ == "__main__":
    wilhelm_main_loop()