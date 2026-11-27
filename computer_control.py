# computer_control.py

from pycaw.pycaw import AudioUtilities


class ComputerControl:

    def __init__(self, volume_step=0.10):

        # Volume adjustment step
        self.volume_step = volume_step

        # Get Windows audio interface
        self.audio_device = (
            AudioUtilities.GetSpeakers()
        )

        # Get audio endpoint interface
        self.audio_interface = (
            self.audio_device.EndpointVolume
        )

    # =============================================
    # Get current volume
    # =============================================

    def get_volume(self):

        """
        Returns system volume as a percentage.
        """

        volume = (
            self.audio_interface
            .GetMasterVolumeLevelScalar()
        )

        return round(volume * 100)

    # =============================================
    # Set volume
    # =============================================

    def set_volume(self, volume):

        """
        Set system volume from 0 to 100.
        """

        # Keep volume within valid range
        volume = max(
            0,
            min(100, volume)
        )

        volume_scalar = volume / 100.0

        self.audio_interface.SetMasterVolumeLevelScalar(
            volume_scalar,
            None
        )

        return self.get_volume()

    # =============================================
    # Increase volume
    # =============================================

    def volume_up(self):

        """
        Increase volume by configured step.
        """

        current_volume = self.get_volume()

        new_volume = (
            current_volume
            + round(self.volume_step * 100)
        )

        new_volume = min(
            100,
            new_volume
        )

        self.set_volume(new_volume)

        return {
            "action": "Volume Up",
            "volume": self.get_volume()
        }

    # =============================================
    # Decrease volume
    # =============================================

    def volume_down(self):

        """
        Decrease volume by configured step.
        """

        current_volume = self.get_volume()

        new_volume = (
            current_volume
            - round(self.volume_step * 100)
        )

        new_volume = max(
            0,
            new_volume
        )

        self.set_volume(new_volume)

        return {
            "action": "Volume Down",
            "volume": self.get_volume()
        }

    # =============================================
    # Mute
    # =============================================

    def mute(self):

        """
        Mute system audio.
        """

        self.audio_interface.SetMute(
            1,
            None
        )

        return {
            "action": "Mute",
            "muted": True
        }

    # =============================================
    # Unmute
    # =============================================

    def unmute(self):

        """
        Unmute system audio.
        """

        self.audio_interface.SetMute(
            0,
            None
        )

        return {
            "action": "Unmute",
            "muted": False
        }

    # =============================================
    # Toggle mute
    # =============================================

    def toggle_mute(self):

        """
        Toggle between muted and unmuted.
        """

        current_mute = (
            self.audio_interface.GetMute()
        )

        if current_mute:

            self.unmute()

            return {
                "action": "Unmute",
                "muted": False
            }

        else:

            self.mute()

            return {
                "action": "Mute",
                "muted": True
            }

    # =============================================
    # Get mute status
    # =============================================

    def is_muted(self):

        return bool(
            self.audio_interface.GetMute()
        )