from playlist_engine import (
    Song,
    SinglyLinkedPlaylist,
    DoublyLinkedPlaylist,
    CircularLinkedPlaylist,
)


def build(playlist_class):
    playlist = playlist_class()
    playlist.add_song(Song(1, "A", "Artist 1", "Album 1", 180))
    playlist.add_song(Song(2, "B", "Artist 2", "Album 2", 240))
    playlist.add_song(Song(3, "C", "Artist 3", "Album 3", 200))
    return playlist


def title(playlist):
    song = playlist.current_song()
    return song.title if song else None


print("=== Singly: A -> B -> C ===")
p = build(SinglyLinkedPlaylist)
print(p.display_playlist())
print("Total duration:", p.total_duration())          # 620
p.next_song()                                          # B
p.next_song()                                          # C
p.next_song()                                          # reports end
print("Selected after advancing at C:", title(p))      # C

print("\n=== Doubly: A <-> B <-> C ===")
p = build(DoublyLinkedPlaylist)
p.next_song()                                          # B
p.next_song()                                          # C
print("After two advances:", title(p))                 # C
p.previous_song()
print("After moving back:", title(p))                  # B

print("\n=== Circular: A -> B -> C -> A ===")
p = build(CircularLinkedPlaylist)
p.next_song()                                          # B
p.next_song()                                          # C
print("At the tail:", title(p))                        # C
p.next_song()
print("After advancing from C:", title(p))             # A

print("\n=== Delete the selected B, then reverse (all three variants) ===")
for cls in (SinglyLinkedPlaylist, DoublyLinkedPlaylist, CircularLinkedPlaylist):
    p = build(cls)
    p.next_song()                                      # select B
    p.remove_song(2)
    print(f"\n{cls.__name__}")
    print("After deleting B:")
    print(p.display_playlist(), end="")                # A, C with C selected
    print("Total duration:", p.total_duration())       # 380
    p.reverse_playlist()
    print("After reversing:")
    print(p.display_playlist(), end="")                # C, A with C selected