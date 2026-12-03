print("==============================")
print("     MUSIC LISTENING ANALYTICS")
print("==============================")

NoOfUsers = int(input("Enter the number of users: "))

Music_List = []

# Initialize total variables
Total_songs = 0

# Collect music details
for i in range(NoOfUsers):

    print("\n========== USER", i + 1, "==========")

    User_name = input("Enter user name: ")

    NoOfSongs = int(input("Enter the number of songs: "))

    User_songs = []

    print("\nEnter song details:")

    for song in range(NoOfSongs):
        Song_name = input("Enter song name: ")
        User_songs.append(Song_name)
        Total_songs += 1

    music = [User_name, User_songs]

    Music_List.append(music)


# Display all music records
print("\n========== MUSIC RECORDS ==========")

for music in Music_List:

    print("\nUser Name:", music[0])
    print("Listening History:")

    for song in music[1]:
        print("-", song)

    print("Total Songs Played:", len(music[1]))
    print("-----------------------------")


# Display music summary
print("\n========== MUSIC SUMMARY ==========")

print("Total Users:", len(Music_List))
print("Total Songs Played:", Total_songs)

print("\nMusic analytics completed successfully!")