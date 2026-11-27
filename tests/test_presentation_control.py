import sys
import os
import time

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from presentation_control import PresentationControl


def main():
    presentation = PresentationControl()

    print("\nPresentation Control Test")
    print("-----------------------")
    print("Open a PowerPoint or Google Slides presentation.")
    print("Make sure the presentation window is focused.")
    print("Testing begins in 5 seconds...")
    time.sleep(5)

    print("\nTesting Start Presentation...")
    presentation.start_presentation()
    time.sleep(5)

    print("\nTesting Next Slide...")
    presentation.next_slide()
    time.sleep(3)

    print("\nTesting Previous Slide...")
    presentation.previous_slide()
    time.sleep(3)

    print("\nTesting Black Screen...")
    presentation.black_screen()
    time.sleep(3)

    print("\nTesting Black Screen Toggle...")
    presentation.black_screen()
    time.sleep(3)

    print("\nTesting Exit Presentation...")
    presentation.exit_presentation()

    print("\nPresentation control test completed!")


if __name__ == "__main__":
    main()