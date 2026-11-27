# test_gesture_recognition.py

import sys
from pathlib import Path

# --------------------------------------------------
# Add project root to Python path
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# --------------------------------------------------
# Import GestureRecognizer
# --------------------------------------------------

from gesture_recognition import GestureRecognizer


recognizer = GestureRecognizer()


# --------------------------------------------------
# Helper Function
# --------------------------------------------------

def create_finger_results(pattern):

    fingers = [
        "Thumb",
        "Index",
        "Middle",
        "Ring",
        "Pinky"
    ]

    results = {}

    for index, finger in enumerate(fingers):

        results[finger] = {
            "extended": pattern[index]
        }

    return results


# --------------------------------------------------
# Test Cases
# --------------------------------------------------

test_cases = {

    # Existing gestures
    "Open Palm": [
        True, True, True, True, True
    ],

    "Fist": [
        False, False, False, False, False
    ],

    "Peace": [
        False, True, True, False, False
    ],

    "Three": [
        False, True, True, True, False
    ],

    "Four": [
        False, True, True, True, True
    ],

    "Pointing": [
        False, True, False, False, False
    ],

    "Rock": [
        False, True, False, False, True
    ],

    "Thumbs Up": [
        True, False, False, False, False
    ],

    "I Love You": [
        True, True, False, False, True
    ],

    # New gestures
    "Call Me": [
        True, False, False, False, True
    ],

    "Pinky Up": [
        False, False, False, False, True
    ],

    "Thumb and Index": [
        True, True, False, False, False
    ],

    "Thumb and Middle": [
        True, False, True, False, False
    ],

    "Thumb and Ring": [
        True, False, False, True, False
    ],

    "Index and Ring": [
        False, True, False, True, False
    ],

    "Index Middle Pinky": [
        False, True, True, False, True
    ],

    "Thumb Index Middle": [
        True, True, True, False, False
    ],

    "Thumb Middle Pinky": [
        True, False, True, False, True
    ]
}


# --------------------------------------------------
# Run Gesture Tests
# --------------------------------------------------

print("\n" + "=" * 60)
print("GESTURE RECOGNITION TEST")
print("=" * 60)

passed_tests = 0
failed_tests = 0

for gesture_name, pattern in test_cases.items():

    finger_results = create_finger_results(
        pattern
    )

    result = recognizer.recognize_gesture(
        finger_results
    )

    recognized_gesture = result["gesture"]

    if recognized_gesture == gesture_name:

        print(f"[PASS] {gesture_name}")
        passed_tests += 1

    else:

        print(f"[FAIL] {gesture_name}")
        print(f"  Expected: {gesture_name}")
        print(f"  Received: {recognized_gesture}")

        failed_tests += 1


# --------------------------------------------------
# Test Unknown Gesture
# --------------------------------------------------

print("\n" + "-" * 60)
print("UNKNOWN GESTURE TEST")
print("-" * 60)

unknown_pattern = [
    False, False, True, False, False
]

unknown_results = create_finger_results(
    unknown_pattern
)

unknown_result = recognizer.recognize_gesture(
    unknown_results
)

if (
    unknown_result["gesture"] == "Unknown"
    and unknown_result["recognized"] is False
):

    print("[PASS] Unknown pattern correctly detected")
    passed_tests += 1

else:

    print("[FAIL] Unknown pattern test")
    print(f"  Received: {unknown_result}")
    failed_tests += 1


# --------------------------------------------------
# Test Duplicate Patterns
# --------------------------------------------------

print("\n" + "-" * 60)
print("DUPLICATE PATTERN TEST")
print("-" * 60)

patterns = list(
    recognizer.gestures.values()
)

unique_patterns = []

for pattern in patterns:

    if pattern not in unique_patterns:

        unique_patterns.append(pattern)


if len(patterns) == len(unique_patterns):

    print("[PASS] All gesture patterns are unique")
    passed_tests += 1

else:

    print("[FAIL] Duplicate gesture patterns found")
    failed_tests += 1


# --------------------------------------------------
# Test Gesture Descriptions
# --------------------------------------------------

print("\n" + "-" * 60)
print("GESTURE DESCRIPTION TEST")
print("-" * 60)

description_tests_passed = 0

for gesture_name in recognizer.gestures:

    description = (
        recognizer.get_gesture_description(
            gesture_name
        )
    )

    if description != "Gesture not recognized":

        print(f"[PASS] Description: {gesture_name}")
        description_tests_passed += 1

    else:

        print(f"[FAIL] Missing description: {gesture_name}")
        failed_tests += 1


passed_tests += description_tests_passed


# --------------------------------------------------
# Test Summary
# --------------------------------------------------

total_tests = (
    len(test_cases)
    + 1
    + 1
    + len(recognizer.gestures)
)

print("\n" + "=" * 60)
print("TEST SUMMARY")
print("=" * 60)

print(f"Gesture Tests: {len(test_cases)}")
print("Unknown Gesture Test: 1")
print("Duplicate Pattern Test: 1")
print(f"Description Tests: {len(recognizer.gestures)}")

print("-" * 60)

print(f"Passed: {passed_tests}")
print(f"Failed: {failed_tests}")
print(f"Total Tests: {total_tests}")

if failed_tests == 0:

    print("\nALL TESTS PASSED! 🎉")

else:

    print("\nSOME TESTS FAILED.")

print("=" * 60)