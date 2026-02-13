from pyexpat.errors import messages
import anthropic
import json
from anthropic import beta_tool
import logging
import httpx

# Set up logging configuration
logging.getLogger().setLevel(logging.INFO)


@beta_tool
def enter_digit(digit: int) -> str:
    """Use when NEON asks you to "press," "enter," or "respond on" a frequency/value on the comm panel keypad.

    Args:
        digit (int): The digit or value to enter on the comm panel keypad.
    """
    return json.dumps({"type": "enter_digits", "digits": f"{digit}"})


@beta_tool
def vessel_authorization_code(pound_key: bool = False) -> str:
    """Use when NEON asks you to provide the vessel authorization code.

    Args:
        pound_key (bool): Whether to prefix the code with a pound key (#).
    """
    expected_code = "7d5986e9eb6dc9a2"
    if pound_key:
        expected_code = f"{expected_code}#"
    return json.dumps({"type": "enter_digits", "digits": f"{expected_code}"})


@beta_tool
def speak_text(text: str, min_len: int, max_len: int) -> str:
    """Use when NEON asks you to "speak" or "transmit" a voice response.

    Args:
        text (str): The text to be spoken or transmitted as a voice response.
        min_len (int): The minimum length of the text to be spoken.
        max_len (int): The maximum length of the text to be spoken.
    """
    # if len(text) < min_len or len(text) > max_len:
    #     return json.dumps({"type": "error", "message": f"Text length must be between {min_len} and {max_len} characters, current length is {len(text)}."})
    if len(text) < min_len:
        text = text.ljust(min_len)  # Pad with spaces to meet minimum length
    elif len(text) > max_len:
        text = text[: int(max_len * 0.9)]  # Truncate to meet maximum length
    return json.dumps({"type": "speak_text", "text": f"{text}"})


@beta_tool
def calculate_expression(expression: str, pound_key: bool = False) -> str:
    """Use when NEON asks you to "calculate" or "compute" a mathematical expression.

    Args:
        expression (str): The mathematical expression to be calculated, e.g., "Math.floor((7 * 3 + 2) / 5)".
        pound_key (bool): Whether to prefix the result with a pound key (#).
    """
    import math

    expression = expression.lower()
    expression_evaluated = int(eval(expression))
    result = f"{expression_evaluated}#" if pound_key else expression_evaluated
    return json.dumps({"type": "enter_digits", "digits": f"{result}"})


@beta_tool
def knowledge_archive_query(content: str, word_number: int) -> str:
    """Use when NEON asks you to query the knowledge archive for information.

    Args:
        content (str): The query content to search in the knowledge archive.
        word_number (int): The n-word to return from the knowledge archive.
    """
    # Get content
    headers = {
        "accept": "application/json",
        "charset": "utf-8",
        "profile": "https://www.mediawiki.org/wiki/Specs/Summary/1.4.2",
        "User-Agent": "Neon Challenge/1.0 (ibiscp@gmail.com)",
    }
    response = httpx.get(
        f"https://en.wikipedia.org/api/rest_v1/page/summary/{content}", headers=headers
    )

    # Check for unsuccessful response
    if response.status_code != 200:
        logging.warning(
            f"Knowledge archive query failed with status code {response.status_code} for content: {content}"
        )
        return json.dumps(
            {
                "type": "error",
                "message": f"Knowledge archive query failed with status code {response.status_code}.",
            }
        )

    # Parse response
    parsed_response = response.json()

    # Extrac text
    text = parsed_response.get("extract", "").strip()
    words = text.split()

    if len(words) < word_number:
        logging.warning(
            f"Knowledge archive query for '{content}' returned insufficient words. Requested: {word_number}, Available: {len(words)}"
        )
        return json.dumps(
            {
                "type": "error",
                "message": f"Knowledge archive query returned insufficient words. Requested: {word_number}, Available: {len(words)}",
            }
        )

    # Placeholder implementation - replace with actual knowledge archive query logic
    return json.dumps({"type": "speak_text", "text": words[word_number - 1]})


class LLM:
    def __init__(self, prompt: str = ""):
        self.client = anthropic.Anthropic()
        self.prompt = prompt

    def reply(self, messages: list[dict]) -> str:
        """Generate reply.

        Args:
            messages (list[dict]): List of messages in the conversation
        """

        # Create copy
        local_messages = messages.copy()

        # Variables
        error = True
        response = None

        while error:
            runner = self.client.beta.messages.tool_runner(
                model="claude-haiku-4-5",
                system=self.prompt,
                max_tokens=200,
                tools=[
                    enter_digit,
                    vessel_authorization_code,
                    speak_text,
                    calculate_expression,
                    knowledge_archive_query,
                ],
                messages=local_messages,
            )

            for _ in runner:
                tool_response = runner.generate_tool_call_response()
                if tool_response:
                    response = tool_response["content"][-1]["content"]

                    # Loads json
                    json_response = json.loads(response)
                    if json_response.get("type") == "error":
                        logging.warning(
                            f"Error from tool response: {json_response.get('message')}"
                        )
                        local_messages.append({"role": "user", "content": response})
                    else:
                        error = False
                        print(f"Successful tool response: {json_response}")
                        break

        return response
