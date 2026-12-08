# Week 1.2, Session 1: Task 6

from pprint import pprint

# Create music database, as a dictionary of strings mapped to lists
music = {
    "Charlie Puth" : "Voicenotes", 
    "The Weekend" : "After Hour",
    "Cortis" : "GreenGreen"
}
# (keys are artist names, values are lists of album names)

# Pretty-print the data structure
pprint(music)

# Display details of one album recorded by a specific artist
print(music["Charlie Puth"][0])

# Additional work 1: store album name and year of the release
# A nested dictionary (album -> year) fits well, since each album has one year
music_years = {
    "Charlie Puth": {"Voicenotes": 2018, "Nine Track Mind": 2016},
    "The Weeknd": {"After Hours": 2020, "Starboy": 2016}
}
pprint(music_years)
print(music_years["The Weekend"]["After Hours"])

# Additional work 2: count the total number of albums
total_albums = sum(len(albums) for albums in music_values())
print(total_albums)