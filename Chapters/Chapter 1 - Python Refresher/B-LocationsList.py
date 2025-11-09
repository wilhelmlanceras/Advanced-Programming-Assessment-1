# locations
locations = ['Dubai','Paris','Switzerland','London','Amsterdam','New York']

# original list + length
print("Original list:", locations)
print("Length:", len(locations))

# alphabetical
print("Alphabetical:", sorted(locations))

# original
print("Still original:", locations)

# reverse alphabetic
print("Reverse alphabetical:", sorted(locations, reverse=True))

# original again
print("Original again:", locations)

# reverse list
locations.reverse()
print("Reversed list:", locations)

# sort alphabetically
locations.sort()
print("Sorted list:", locations)

# sort reverse alphabetically
locations.sort(reverse=True)
print("Reverse sorted list:", locations)