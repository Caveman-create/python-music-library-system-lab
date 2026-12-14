class Song:
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artists_count = {}
    # Alias - test uses singular artist_count, instructions use plural artists_count
    # Keep them pointing to the same dict so they stay in sync
    artist_count = artists_count

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre
        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # Test resets Song.artist_count = {} before creating songs,
        # so sync artists_count to artist_count first
        if cls.artists_count is not cls.artist_count:
            cls.artists_count = cls.artist_count
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
        cls.artist_count = cls.artists_count

    # Alias for singular name used in tests
    @classmethod
    def add_to_artist_count(cls, artist):
        cls.add_to_artists_count(artist)