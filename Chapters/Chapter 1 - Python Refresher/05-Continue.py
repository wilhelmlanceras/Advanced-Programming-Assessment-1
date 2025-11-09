# counter
count = 0

# first question
answer = input("Do you want to continue? (y/n): ").upper()

# keep going while Y
while answer == "Y":
    count += 1
    answer = input("Do you want to continue? (y/n): ").upper()

# show count
print("The loop ran", count, "times.")