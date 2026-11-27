from pynput.keyboard import Controller, Key
import time


class KeyboardControl:
    def __init__(self, cooldown=0.3):
        self.keyboard = Controller()

        self.cooldown = cooldown
        self.last_key_press = {}

    # ---------------------------------------------
    # Core Key Press Function
    # ---------------------------------------------

    def press_key(self, key):
        current_time = time.time()

        last_press = self.last_key_press.get(key, 0)

        if current_time - last_press < self.cooldown:
            return False

        self.keyboard.press(key)
        self.keyboard.release(key)

        self.last_key_press[key] = current_time

        return True

    # ---------------------------------------------
    # Basic Keys
    # ---------------------------------------------

    def press_enter(self):
        return self.press_key(Key.enter)

    def press_escape(self):
        return self.press_key(Key.esc)

    def press_tab(self):
        return self.press_key(Key.tab)

    def press_space(self):
        return self.press_key(Key.space)

    def press_backspace(self):
        return self.press_key(Key.backspace)

    # ---------------------------------------------
    # Arrow Keys
    # ---------------------------------------------

    def press_up(self):
        return self.press_key(Key.up)

    def press_down(self):
        return self.press_key(Key.down)

    def press_left(self):
        return self.press_key(Key.left)

    def press_right(self):
        return self.press_key(Key.right)

    # ---------------------------------------------
    # Navigation Keys
    # ---------------------------------------------

    def press_home(self):
        return self.press_key(Key.home)

    def press_end(self):
        return self.press_key(Key.end)

    def press_page_up(self):
        return self.press_key(Key.page_up)

    def press_page_down(self):
        return self.press_key(Key.page_down)

    # ---------------------------------------------
    # Reset
    # ---------------------------------------------

    def reset(self):
        self.last_key_press.clear()

    # ---------------------------------------------
    # Cleanup
    # ---------------------------------------------

    def cleanup(self):
        self.reset()