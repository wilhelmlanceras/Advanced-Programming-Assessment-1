# films
films = {
    "John Wick": {"Director": "Chad Stahelski", "Year": 2014, "Genre": "Action"},
    "Iron Man": {"Director": "Jon Favreau", "Year": 2008, "Genre": "Action/Sci-Fi"},
    "The Purge": {"Director": "James DeMonaco", "Year": 2013, "Genre": "Horror/Thriller"}
}

# show details
for title, details in films.items():
    print("Title:", title)
    for key, value in details.items():
        print(key + ":", value)
    print()