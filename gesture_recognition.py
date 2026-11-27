# gesture_recognition.py


class GestureRecognizer:

    def __init__(self):

        # --------------------------------------------------
        # Gesture Library
        # Finger order: Thumb, Index, Middle, Ring, Pinky
        # True = Extended
        # False = Folded
        # --------------------------------------------------

        self.gestures = {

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

            # --------------------------------------------------
            # New gestures
            # --------------------------------------------------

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

        # Finger order used by the system
        self.finger_order = [
            "Thumb",
            "Index",
            "Middle",
            "Ring",
            "Pinky"
        ]

        # --------------------------------------------------
        # Gesture Descriptions
        # --------------------------------------------------

        self.descriptions = {

            "Open Palm":
                "All five fingers are raised",

            "Fist":
                "All five fingers are folded",

            "Peace":
                "Index and middle fingers are raised",

            "Three":
                "Index, middle, and ring fingers are raised",

            "Four":
                "Index, middle, ring, and pinky fingers are raised",

            "Pointing":
                "Only the index finger is raised",

            "Rock":
                "Index and pinky fingers are raised",

            "Thumbs Up":
                "Only the thumb is raised",

            "I Love You":
                "Thumb, index, and pinky fingers are raised",

            "Call Me":
                "Thumb and pinky fingers are raised",

            "Pinky Up":
                "Only the pinky finger is raised",

            "Thumb and Index":
                "Thumb and index fingers are raised",

            "Thumb and Middle":
                "Thumb and middle fingers are raised",

            "Thumb and Ring":
                "Thumb and ring fingers are raised",

            "Index and Ring":
                "Index and ring fingers are raised",

            "Index Middle Pinky":
                "Index, middle, and pinky fingers are raised",

            "Thumb Index Middle":
                "Thumb, index, and middle fingers are raised",

            "Thumb Middle Pinky":
                "Thumb, middle, and pinky fingers are raised",

            "Unknown":
                "Gesture not recognized"
        }

    # --------------------------------------------------
    # Convert Finger Results to Pattern
    # --------------------------------------------------

    def get_finger_pattern(self, finger_results):

        """
        Convert finger detection results into a Boolean pattern.
        """

        pattern = []

        for finger in self.finger_order:

            is_extended = (
                finger_results[finger]["extended"]
            )

            pattern.append(is_extended)

        return pattern

    # --------------------------------------------------
    # Recognize Gesture
    # --------------------------------------------------

    def recognize_gesture(self, finger_results):

        """
        Identify the hand gesture using its finger pattern.
        """

        pattern = self.get_finger_pattern(
            finger_results
        )

        # Compare pattern against gesture library
        for gesture_name, gesture_pattern in (
            self.gestures.items()
        ):

            if pattern == gesture_pattern:

                return {
                    "gesture": gesture_name,
                    "pattern": pattern,
                    "recognized": True
                }

        # No matching gesture
        return {
            "gesture": "Unknown",
            "pattern": pattern,
            "recognized": False
        }

    # --------------------------------------------------
    # Get Gesture Description
    # --------------------------------------------------

    def get_gesture_description(self, gesture_name):

        return self.descriptions.get(
            gesture_name,
            "Gesture not recognized"
        )