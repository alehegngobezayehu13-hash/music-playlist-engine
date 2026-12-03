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