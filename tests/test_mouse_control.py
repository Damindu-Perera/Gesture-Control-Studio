import sys
import os
import time

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from mouse_control import MouseControl


def main():
    mouse = MouseControl(smoothing=0.7)

    print("\nMouse Control Test")
    print("-----------------")

    print("Screen size:", mouse.get_screen_size())
    print("Current position:", mouse.get_position())

    print("\nMoving cursor to center...")
    mouse.move_to(0.5, 0.5)
    time.sleep(1)

    print("\nMoving cursor to top-left...")
    mouse.move_to(0.0, 0.0)
    time.sleep(1)

    print("\nMoving cursor to bottom-right...")
    mouse.move_to(1.0, 1.0)
    time.sleep(1)

    print("\nMoving cursor to center again...")
    mouse.move_to(0.5, 0.5)
    time.sleep(1)

    print("\nTesting left click...")
    mouse.left_click()
    time.sleep(1)

    print("\nTesting right click...")
    mouse.right_click()
    time.sleep(1)

    print("\nTesting double click...")
    mouse.double_click()
    time.sleep(1)

    print("\nTesting drag...")
    mouse.toggle_drag()
    time.sleep(1)

    mouse.move_to(0.7, 0.7)
    time.sleep(1)

    mouse.toggle_drag()

    print("\nMouse control test completed!")


if __name__ == "__main__":
    main()