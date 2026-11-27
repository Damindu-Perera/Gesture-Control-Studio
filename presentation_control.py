from pynput.keyboard import Controller, Key


class PresentationControl:
    """Control presentation slides using keyboard shortcuts."""

    def __init__(self):
        self.keyboard = Controller()

    def next_slide(self):
        """Move to the next slide."""
        self.keyboard.press(Key.right)
        self.keyboard.release(Key.right)
        print("Presentation: Next slide")

    def previous_slide(self):
        """Move to the previous slide."""
        self.keyboard.press(Key.left)
        self.keyboard.release(Key.left)
        print("Presentation: Previous slide")

    def start_presentation(self):
        """Start slideshow using F5."""
        self.keyboard.press(Key.f5)
        self.keyboard.release(Key.f5)
        print("Presentation: Start slideshow")

    def black_screen(self):
        """Toggle black screen in supported presentation apps."""
        self.keyboard.press("b")
        self.keyboard.release("b")
        print("Presentation: Black screen toggle")

    def exit_presentation(self):
        """Exit slideshow using Escape."""
        self.keyboard.press(Key.esc)
        self.keyboard.release(Key.esc)
        print("Presentation: Exit slideshow")