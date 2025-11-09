# list of marks
marks = [("CodeLab I",67),
         ("web Development", 75),
         ("CodeLabII",74),
         ("Smartphone Apps",68),
         ("Games Development",70),
         ("Responsive web",65)]

# sort low to high
low_to_high = sorted(marks, key=lambda x: x[1])
print("Marks low to high:", low_to_high)

# sort high to low
high_to_low = sorted(marks, key=lambda x: x[1], reverse=True)
print("Marks high to low:", high_to_low)