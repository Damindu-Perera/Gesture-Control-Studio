from keyboard_control import KeyboardControl


def test_initialization():
    keyboard = KeyboardControl()

    assert keyboard.keyboard is not None
    assert keyboard.cooldown == 0.3
    assert keyboard.last_key_press == {}

    print("KeyboardControl initialized successfully")


def test_keyboard_methods():
    keyboard = KeyboardControl()

    methods = [
        "press_enter",
        "press_escape",
        "press_tab",
        "press_space",
        "press_backspace",
        "press_up",
        "press_down",
        "press_left",
        "press_right",
        "press_home",
        "press_end",
        "press_page_up",
        "press_page_down",
    ]

    for method in methods:
        assert callable(getattr(keyboard, method))

    print("All keyboard methods verified")


def test_reset():
    keyboard = KeyboardControl()

    keyboard.last_key_press["test"] = 123

    keyboard.reset()

    assert keyboard.last_key_press == {}

    print("Keyboard reset test passed")


def test_cleanup():
    keyboard = KeyboardControl()

    keyboard.last_key_press["test"] = 123

    keyboard.cleanup()

    assert keyboard.last_key_press == {}

    print("Keyboard cleanup test passed")


if __name__ == "__main__":
    test_initialization()
    test_keyboard_methods()
    test_reset()
    test_cleanup()

    print("\nAll keyboard control tests passed!")