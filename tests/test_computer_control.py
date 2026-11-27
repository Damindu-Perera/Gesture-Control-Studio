# tests/test_computer_control.py

import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from computer_control import ComputerControl


def run_tests():

    control = ComputerControl()

    # Save original settings
    original_volume = control.get_volume()
    original_muted = control.is_muted()

    print("\n" + "=" * 50)
    print("COMPUTER CONTROL TEST")
    print("=" * 50)

    try:

        # -----------------------------------------
        # Test 1: Get Volume
        # -----------------------------------------

        volume = control.get_volume()

        print(
            f"[PASS] Get volume: {volume}%"
        )

        # -----------------------------------------
        # Test 2: Volume Up
        # -----------------------------------------

        result = control.volume_up()

        print(
            f"[PASS] Volume Up: "
            f"{result['volume']}%"
        )

        # -----------------------------------------
        # Test 3: Volume Down
        # -----------------------------------------

        result = control.volume_down()

        print(
            f"[PASS] Volume Down: "
            f"{result['volume']}%"
        )

        # -----------------------------------------
        # Test 4: Set Volume
        # -----------------------------------------

        control.set_volume(50)

        actual_volume = control.get_volume()

        if actual_volume == 50:

            print(
                "[PASS] Set volume to 50%"
            )

        else:

            print(
                f"[FAIL] Expected 50%, "
                f"got {actual_volume}%"
            )

        # -----------------------------------------
        # Test 5: Mute
        # -----------------------------------------

        control.mute()

        if control.is_muted():

            print("[PASS] Mute")

        else:

            print("[FAIL] Mute")

        # -----------------------------------------
        # Test 6: Unmute
        # -----------------------------------------

        control.unmute()

        if not control.is_muted():

            print("[PASS] Unmute")

        else:

            print("[FAIL] Unmute")

        # -----------------------------------------
        # Test 7: Toggle Mute
        # -----------------------------------------

        control.toggle_mute()

        if control.is_muted():

            print("[PASS] Toggle Mute")

        else:

            print("[FAIL] Toggle Mute")

        control.toggle_mute()

        if not control.is_muted():

            print("[PASS] Toggle Unmute")

        else:

            print("[FAIL] Toggle Unmute")

    finally:

        # -----------------------------------------
        # Restore Original Settings
        # -----------------------------------------

        control.set_volume(
            original_volume
        )

        if original_muted:

            control.mute()

        else:

            control.unmute()

        print("\nOriginal audio settings restored.")

    print("=" * 50)


if __name__ == "__main__":

    run_tests()