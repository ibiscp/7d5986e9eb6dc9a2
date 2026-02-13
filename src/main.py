import asyncio
import websockets
from llm_anthropic import LLM
import logging
from prompt import PROMPT
import json
import time
import concurrent.futures

# Set up logging configuration
logging.getLogger().setLevel(logging.INFO)


async def connect_and_communicate():
    # The URI for a secure connection starts with wss://
    uri = "wss://neonhealth.software/agent-puzzle/challenge"
    message_buffer = []
    received_time = 0

    # Initialize the LLM client with the prompt
    client = LLM(prompt=PROMPT)

    # Use an async context manager for automatic connection and cleanup
    async with websockets.connect(uri) as websocket:
        while True:
            try:
                # Wait for a message from the server with a timeout
                response = await asyncio.wait_for(websocket.recv(), timeout=5)
                received_time = time.time()
                # logging.info(f"Received message: {response}")

                # Parse response to json
                parsed_response = json.loads(response)
                # logging.info(f"Parsed response: {parsed_response}")

                # Check message type
                if parsed_response.get("type") == "success":
                    print("\nSuccess message received.\n")
                    break
                elif parsed_response.get("type") == "error":
                    print(
                        f"\nReceived an error message: {parsed_response.get('message')}\n"
                    )
                    break

                # Order messages by timestamp
                fragments = parsed_response.get("message", [])
                fragments.sort(key=lambda msg: msg["timestamp"])
                # logging.info(f"Received {len(fragments)} messages, processing with LLM.")

                # Extract content from messages and concatenate
                concatenated_content = " ".join(msg["word"] for msg in fragments)
                print(f"\n{received_time}: {concatenated_content}")

                # Append to message buffer
                message_buffer.append({"role": "user", "content": concatenated_content})

                # Process the concatenated content with the LLM
                llm_response = client.reply(message_buffer)
                print(f"{time.time() - received_time}: {llm_response}")

                # def task(run):
                #     return client.reply(message_buffer)

                # # Use ThreadPoolExecutor for concurrency
                # with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
                #     # Submit all tasks and store the future objects in a list
                #     futures = [executor.submit(task, name) for name in range(3)]

                #     # Iterate over completed futures as they finish
                #     for future in concurrent.futures.as_completed(futures):
                #         # Get the result from the first completed future
                #         llm_response = future.result()
                #         print(f"{time.time() - received_time}: {llm_response}")

                #         # Break the loop and proceed with the first result
                #         break

                # Append LLM response to message buffer for context in future interactions
                message_buffer.append({"role": "assistant", "content": llm_response})

                # Send a message
                await websocket.send(llm_response)
            except asyncio.TimeoutError:
                # No message received within the timeout period, continue waiting
                pass


# Run the asynchronous function
if __name__ == "__main__":
    asyncio.run(connect_and_communicate())
