class playlist:
    def __init__(self, name, genre):
        self.name= name
        self.genre= genre
        self.songs=[]
        print(f"playlist '{self.name}' ({self.genre}) is ready")

    def add_song(self, song):
        if song == "":
            print("song name cannot be empty.")
        else:
            self.songs.append(song)
            print(f"'{song}' added to {self.name}.")

    def remove_song(self,song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"'{song}' removed.")
        else:
            print(f"'{song}' is not in the playlist.")

    def display(self):

        print(f"---{self.name} ({self.genre}), songs:{len(self.songs)}---")

        number=1
        for song in self .songs:
            print(f"{number}. {song}")
            number = number + 1

    def __del__(self):
      print(f"playlist '{self.name}'deleted. Goodbye!")


my_playlist=Playlist("Road trip mix", "pop")

while True:

    print("\n1. Add 2. remove 3. view 4. delete and quit")
    choice= input ("choice: ").strip()
    if choice =="1":
        my_playlist.add_song(input("song name: ").strip())
    elif choice == "2":