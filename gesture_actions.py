# gesture_actions.py

import time


class GestureActions:

    def __init__(self, cooldown=1.5):

        # Cooldown prevents an action from triggering
        # repeatedly while a gesture is held.
        self.cooldown = cooldown

        # Store the last trigger time for each gesture.
        self.last_trigger_time = {}

        # Map all recognized gestures to actions.
        self.action_map = {

            # -----------------------------------------
            # Original gestures
            # -----------------------------------------

            "Thumbs Up":
                "Confirmation received",

            "Peace":
                "Special mode activated",

            "Open Palm":
                "Demo state reset",

            "Pointing":
                "Selection mode activated",

            "Fist":
                "Demo stopped",

            "Rock":
                "Alert triggered",

            "Three":
                "Mode 3 activated",

            "Four":
                "Mode 4 activated",

            # -----------------------------------------
            # New gestures
            # -----------------------------------------

            "I Love You":
                "I Love You gesture recognized",

            "Call Me":
                "Call Me gesture recognized",

            "Pinky Up":
                "Pinky gesture recognized",

            "Thumb and Index":
                "Thumb and index gesture recognized",

            "Thumb and Middle":
                "Thumb and middle gesture recognized",

            "Thumb and Ring":
                "Thumb and ring gesture recognized",

            "Index and Ring":
                "Index and ring gesture recognized",

            "Index Middle Pinky":
                "Three-finger combination recognized",

            "Thumb Index Middle":
                "Thumb, index and middle combination recognized",

            "Thumb Middle Pinky":
                "Thumb, middle and pinky combination recognized"
        }

    # =============================================
    # Execute Gesture Action
    # =============================================

    def execute_action(
        self,
        gesture,
        current_time=None
    ):

        """
        Execute an action when a stabilized gesture
        is detected.

        Cooldown prevents repeated triggering while
        the gesture is held.
        """

        # Ignore unrecognized or waiting gestures.
        if gesture in [
            "Unknown",
            "Waiting...",
            None
        ]:

            return None

        # Use current time if not provided.
        if current_time is None:

            current_time = time.time()

        # Check whether the gesture has an action.
        if gesture not in self.action_map:

            return None

        # Get previous trigger time.
        last_trigger = self.last_trigger_time.get(
            gesture,
            0
        )

        # Check cooldown.
        if (
            current_time - last_trigger
            < self.cooldown
        ):

            return None

        # Update trigger time.
        self.last_trigger_time[gesture] = (
            current_time
        )

        # Get action description.
        action_message = self.action_map[gesture]

        # Print demonstration action.
        print(
            f"[ACTION] {gesture}: "
            f"{action_message}"
        )

        # Return action information.
        return {
            "gesture": gesture,
            "action": action_message,
            "triggered": True
        }

    # =============================================
    # Reset Action Cooldowns
    # =============================================

    def reset(self):

        self.last_trigger_time.clear()