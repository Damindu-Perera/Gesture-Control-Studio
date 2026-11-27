import tkinter as tk
from pynput.mouse import Controller, Button
import time


class MouseControl:
    def __init__(self, smoothing=0.3):
        self.mouse = Controller()

        # Get screen dimensions
        root = tk.Tk()
        root.withdraw()

        self.screen_width = root.winfo_screenwidth()
        self.screen_height = root.winfo_screenheight()

        root.destroy()

        # Cursor smoothing
        self.smoothing = smoothing
        self.previous_x = None
        self.previous_y = None

        # Mouse state
        self.left_click_cooldown = 0.3
        self.right_click_cooldown = 0.3
        self.double_click_cooldown = 0.5

        self.last_left_click = 0
        self.last_right_click = 0
        self.last_double_click = 0

        self.dragging = False

    # --------------------------------------------------
    # Cursor Movement
    # --------------------------------------------------

    def move_to(self, normalized_x, normalized_y):
        """
        Move cursor using normalized coordinates (0.0 - 1.0).

        Horizontal movement is mirrored to match the webcam preview.
        """

        # Mirror horizontal movement
        normalized_x = 1.0 - normalized_x

        # Keep coordinates within screen boundaries
        normalized_x = max(0.0, min(1.0, normalized_x))
        normalized_y = max(0.0, min(1.0, normalized_y))

        # Convert normalized coordinates to screen coordinates
        target_x = int(normalized_x * self.screen_width)
        target_y = int(normalized_y * self.screen_height)

        # Apply smoothing
        if self.previous_x is None or self.previous_y is None:
            smooth_x = target_x
            smooth_y = target_y
        else:
            smooth_x = int(
                self.previous_x
                + (target_x - self.previous_x) * self.smoothing
            )

            smooth_y = int(
                self.previous_y
                + (target_y - self.previous_y) * self.smoothing
            )

        # Move cursor
        self.mouse.position = (smooth_x, smooth_y)

        # Store previous position
        self.previous_x = smooth_x
        self.previous_y = smooth_y

    # --------------------------------------------------
    # Mouse Clicks
    # --------------------------------------------------

    def left_click(self):
        current_time = time.time()

        if current_time - self.last_left_click >= self.left_click_cooldown:
            self.mouse.click(Button.left, 1)
            self.last_left_click = current_time

    def right_click(self):
        current_time = time.time()

        if current_time - self.last_right_click >= self.right_click_cooldown:
            self.mouse.click(Button.right, 1)
            self.last_right_click = current_time

    def double_click(self):
        current_time = time.time()

        if current_time - self.last_double_click >= self.double_click_cooldown:
            self.mouse.click(Button.left, 2)
            self.last_double_click = current_time

    # --------------------------------------------------
    # Drag Control
    # --------------------------------------------------

    def toggle_drag(self):
        if self.dragging:
            self.stop_drag()
        else:
            self.start_drag()

    def start_drag(self):
        if not self.dragging:
            self.mouse.press(Button.left)
            self.dragging = True

    def stop_drag(self):
        if self.dragging:
            self.mouse.release(Button.left)
            self.dragging = False

    # --------------------------------------------------
    # Reset
    # --------------------------------------------------

    def reset(self):
        """
        Reset mouse control state.
        """

        self.stop_drag()

        self.previous_x = None
        self.previous_y = None

    # --------------------------------------------------
    # Cleanup
    # --------------------------------------------------

    def cleanup(self):
        """
        Release any pressed mouse buttons.
        """

        self.stop_drag()