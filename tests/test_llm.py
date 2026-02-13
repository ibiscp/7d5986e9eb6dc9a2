from src.llm_anthropic import enter_digit, speak_text, calculate_expression


def test_enter_digit():
    assert enter_digit(3) == '{"type": "enter_digits", "digits": "3"}'


def test_speak_text():
    assert (
        speak_text("Hello World!", 1, 100)
        == '{"type": "speak_text", "text": "Hello World!"}'
    )


def test_calculate_expression():
    assert (
        calculate_expression("Math.floor((7 * 3 + 2) / 5)", pound_key=False)
        == '{"type": "enter_digits", "digits": "4"}'
    )
    assert (
        calculate_expression("Math.floor((7 * 3 + 2) / 5)", pound_key=True)
        == '{"type": "enter_digits", "digits": "4#"}'
    )
