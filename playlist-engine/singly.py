from .models import SongNode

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