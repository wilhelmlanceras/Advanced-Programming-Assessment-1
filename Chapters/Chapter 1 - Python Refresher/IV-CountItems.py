# list
staff = ["Arshiya", "Usman", "Iftikhar", "Usman","Rafia", "Mary", "Anmol","Zainab",
         "Iftikhar", "Arshiya","Rafia","Jake"]

# dictionary to store counts
count_dict = {}

# count each name
for name in staff:
    if name in count_dict:
        count_dict[name] += 1
    else:
        count_dict[name] = 1

# show results
for name, count in count_dict.items():
    print(name, "appears", count, "times")