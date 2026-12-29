
import random

playlist = []

while True:
    print("\n===== PLAYLIST ORGANIZER =====")
    print("1. Add a song")
    print("2. Remove a song")
    print("3. Display playlist")
    print("4. Shuffle playlist")
    print("5. Sort alphabetically")
    print("6. Find longest song title")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        song = input("Enter song title: ")
        playlist.append(song)
        print(f"'{song}' added to playlist!")

    elif choice == "2":
        song = input("Enter song title to remove: ")

        if song in playlist:
            playlist.remove(song)
            print(f"'{song}' removed successfully!")
        else:
            print("Song not found!")

    elif choice == "3":
        if playlist:
            print("\nYour Playlist:")
            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song}")
        else:
            print("Your playlist is empty!")

    elif choice == "4":
        random.shuffle(playlist)
        print("Playlist shuffled!")

    elif choice == "5":
        playlist.sort(key=str.lower)
        print("Playlist sorted alphabetically!")

    elif choice == "6":
        if playlist:
            longest = max(playlist, key=len)
            print(f"Longest song title: {longest}")
            print(f"Number of characters: {len(longest)}")
        else:
            print("Your playlist is empty!")

    elif choice == "7":
        print("Exiting Playlist Organizer. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")
