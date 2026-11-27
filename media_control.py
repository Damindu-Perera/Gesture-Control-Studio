from pynput.keyboard import Controller, Key


class MediaControl:
    """Control media playback using keyboard media keys."""

    def __init__(self):
        self.keyboard = Controller()

    def play_pause(self):
        """Toggle media playback."""
        self.keyboard.press(Key.media_play_pause)
        self.keyboard.release(Key.media_play_pause)
        print("Media: Play/Pause")

    def next_track(self):
        """Skip to the next track."""
        self.keyboard.press(Key.media_next)
        self.keyboard.release(Key.media_next)
        print("Media: Next track")

    def previous_track(self):
        """Go to the previous track."""
        self.keyboard.press(Key.media_previous)
        self.keyboard.release(Key.media_previous)
        print("Media: Previous track")