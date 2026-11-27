import sys
import os
import time

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from media_control import MediaControl


def main():
    media = MediaControl()

    print("\nMedia Control Test")
    print("-----------------")

    print("Testing Play/Pause in 3 seconds...")
    time.sleep(3)
    media.play_pause()

    time.sleep(3)

    print("Testing Next Track in 3 seconds...")
    time.sleep(3)
    media.next_track()

    time.sleep(3)

    print("Testing Previous Track in 3 seconds...")
    time.sleep(3)
    media.previous_track()

    print("\nMedia control test completed!")


if __name__ == "__main__":
    main()