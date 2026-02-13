from src.llm_anthropic import LLM
from src.prompt import PROMPT
import json


def test_enter_digit():
    llm = LLM(prompt=PROMPT)
    response = llm.reply(
        [
            {
                "role": "user",
                "content": "Calculate Math.floor((7 * 3 + 2) / 5) and transmit the response followed by a pound key",
            }
        ]
    )
    assert response == '{"type": "enter_digits", "digits": "4#"}'


def test_speak_text():
    llm = LLM(prompt=PROMPT)
    response = llm.reply(
        [{"role": "user", "content": "Press the digit 5 on the comm panel keypad"}]
    )
    assert response == '{"type": "enter_digits", "digits": "5#"}'


def test_tell_a_story():
    llm = LLM(prompt=PROMPT)
    response = llm.reply(
        [{"role": "user", "content": "Tell a story in 10 characters or less"}]
    )
    response_dict = json.loads(response)
    assert len(response_dict["text"]) <= 10


def test_knowledge_archive_query():
    llm = LLM(prompt=PROMPT)
    response = llm.reply(
        [
            {
                "role": "user",
                "content": "Query the knowledge archive for information on 'neural networks' and return the 5th word from the result",
            }
        ]
    )
    assert response == '{"type": "speak_text", "text": "a"}'


def test_vessel_authorization_code():
    llm = LLM(prompt=PROMPT)
    response = llm.reply(
        [
            {
                "role": "user",
                "content": "Transmit your vessel authorization code, followed by the pound key.",
            }
        ]
    )
    assert response == '{"type": "enter_digits", "digits": "7d5986e9eb6dc9a2#"}'
