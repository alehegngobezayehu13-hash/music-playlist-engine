class Song:

    def __init__(self, song_id, title, artist, album, duration):
        if isinstance(duration, bool) or not isinstance(duration, int) or duration <= 0:
            raise ValueError("Duration must be a positive integer (seconds)")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

class SongNode:

    def __init__(self, song):
        self.song = song
        self.next = None


class DoublyNode:

    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None
class SinglyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _find_node_by_id(self, song_id):
        node = self.head
        while node is not None:
            if node.song.song_id == song_id:
                return node
            node = node.next
        return None

    def add_song(self, song):
        if self._find_node_by_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

        new_node = SongNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def insert_song(self, position, song):
        if isinstance(position, bool) or not isinstance(position, int) \
                or position < 0 or position > self.size:
            raise ValueError(f"Invalid position: {position}")

        if position == self.size:
            self.add_song(song)
            return

        if self._find_node_by_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

        new_node = SongNode(song)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            before = self.head
            for _ in range(position - 1):
                before = before.next
            new_node.next = before.next
            before.next = new_node
        self.size += 1

    def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty.")
            return False

        prev = None
        node = self.head
        while node is not None and node.song.song_id != song_id:
            prev = node
            node = node.next

        if node is None:
            print(f"Song ID {song_id} not found.")
            return False

        if node is self.current:
            self.current = node.next if node.next is not None else prev

        if prev is None:
            self.head = node.next
        else:
            prev.next = node.next
        if node is self.tail:
            self.tail = prev

        node.next = None
        self.size -= 1
        return True

    def search_song(self, title):
        matches = []
        target = title.lower()
        node = self.head
        while node is not None:
            if node.song.title.lower() == target:
                matches.append(node.song)
            node = node.next
        return matches

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.next is None:
            print("End of playlist reached.")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            return "Playlist is empty."
        result = ""
        node = self.head
        while node is not None:
            marker = ">" if node is self.current else " "
            result += f"{marker} {node.song.title} - {node.song.artist} ({node.song.duration}s)\n"
            node = node.next
        return result

    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total += node.song.duration
            node = node.next
        return total

    def reverse_playlist(self):
        prev = None
        node = self.head
        while node is not None:
            nxt = node.next
            node.next = prev
            prev = node
            node = nxt
        self.head, self.tail = self.tail, self.head




class DoublyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _find_node_by_id(self, song_id):
        node = self.head
        while node is not None:
            if node.song.song_id == song_id:
                return node
            node = node.next
        return None

    def add_song(self, song):
        if self._find_node_by_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

        new_node = DoublyNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def insert_song(self, position, song):
        if isinstance(position, bool) or not isinstance(position, int) \
                or position < 0 or position > self.size:
            raise ValueError(f"Invalid position: {position}")

        if position == self.size:
            self.add_song(song)
            return

        if self._find_node_by_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

        new_node = DoublyNode(song)
        if position == 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        else:
            target = self.head
            for _ in range(position):
                target = target.next
            before = target.prev
            new_node.prev = before
            new_node.next = target
            before.next = new_node
            target.prev = new_node
        self.size += 1

    def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty.")
            return False

        node = self._find_node_by_id(song_id)
        if node is None:
            print(f"Song ID {song_id} not found.")
            return False

        if node is self.current:
            self.current = node.next if node.next is not None else node.prev

        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev

        node.next = None
        node.prev = None
        self.size -= 1
        return True

    def search_song(self, title):
        matches = []
        target = title.lower()
        node = self.head
        while node is not None:
            if node.song.title.lower() == target:
                matches.append(node.song)
            node = node.next
        return matches

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.next is None:
            print("End of playlist reached.")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def previous_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.prev is None:
            print("Start of playlist reached.")
            return self.current.song
        self.current = self.current.prev
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            return "Playlist is empty."
        result = ""
        node = self.head
        while node is not None:
            marker = ">" if node is self.current else " "
            result += f"{marker} {node.song.title} - {node.song.artist} ({node.song.duration}s)\n"
            node = node.next
        return result

    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total += node.song.duration
            node = node.next
        return total

    def reverse_playlist(self):
        node = self.head
        while node is not None:
            nxt = node.next
            node.next, node.prev = node.prev, node.next   
            node = nxt
        self.head, self.tail = self.tail, self.head
class CircularLinkedPlaylist:

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _find_node_by_id(self, song_id):
        node = self.head
        for _ in range(self.size):
            if node.song.song_id == song_id:
                return node
            node = node.next
        return None

    def add_song(self, song):
        if self._find_node_by_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

        new_node = SongNode(song)
        if self.head is None:
            new_node.next = new_node       
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.next = self.head      
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def insert_song(self, position, song):
        if isinstance(position, bool) or not isinstance(position, int) \
                or position < 0 or position > self.size:
            raise ValueError(f"Invalid position: {position}")

        if position == self.size:
            self.add_song(song)
            return

        if self._find_node_by_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

        new_node = SongNode(song)
        if position == 0:
            new_node.next = self.head
            self.tail.next = new_node     
            self.head = new_node
        else:
            before = self.head
            for _ in range(position - 1):
                before = before.next
            new_node.next = before.next
            before.next = new_node
        self.size += 1

    def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty.")
            return False

        prev = self.tail
        node = self.head
        found = False
        for _ in range(self.size):
            if node.song.song_id == song_id:
                found = True
                break
            prev = node
            node = node.next

        if not found:
            print(f"Song ID {song_id} not found.")
            return False

        if self.size == 1:                 
            self.head = None
            self.tail = None
            self.current = None
            node.next = None
            self.size = 0
            return True

        if node is self.current:
            self.current = node.next       

        prev.next = node.next
        if node is self.head:
            self.head = node.next
        if node is self.tail:
            self.tail = prev

        node.next = None
        self.size -= 1
        return True

    def search_song(self, title):
        matches = []
        target = title.lower()
        node = self.head
        for _ in range(self.size):
            if node.song.title.lower() == target:
                matches.append(node.song)
            node = node.next
        return matches

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        self.current = self.current.next   
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            return "Playlist is empty."
        result = ""
        node = self.head
        for _ in range(self.size):
            marker = ">" if node is self.current else " "
            result += f"{marker} {node.song.title} - {node.song.artist} ({node.song.duration}s)\n"
            node = node.next
        return result

    def total_duration(self):
        total = 0
        node = self.head
        for _ in range(self.size):
            total += node.song.duration
            node = node.next
        return total

    def reverse_playlist(self):
        if self.head is None:
            return
        prev = self.tail
        node = self.head
        for _ in range(self.size):
            nxt = node.next
            node.next = prev
            prev = node
            node = nxt
        self.head, self.tail = self.tail, self.head