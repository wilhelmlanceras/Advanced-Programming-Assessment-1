# years
years = (2017, 2003, 2011, 2005, 1987, 2009, 2020, 2018, 2009)

# index -3
print("Value at index -3:", years[-3])

# reverse
reversed_years = years[::-1]
print("Original tuple:", years)
print("Reversed tuple:", reversed_years)

# count 2009
print("2009 appears:", years.count(2009), "times")

# index of 2018
print("Index of 2018:", years.index(2018))

# length
print("Length of tuple:", len(years))