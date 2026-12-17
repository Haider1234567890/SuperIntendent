
import ollama

from config import MODEL_NAME, CONTEXT_SIZE, TEMPERATURE


class SuperintendentBrain:

    def __init__(self):
        self.model = MODEL_NAME

    def check_connection(self):
        """Check whether the local AI service is available."""

        try:
            ollama.list()
            return True

        except Exception as error:
            print("SUPERINTENDENT ERROR:")
            print("Unable to connect to the local AI service.")
            print(error)
            return False

    def respond(self, messages):
        """Send conversation history to the local model."""

        try:
            response = ollama.chat(
                model=self.model,
                messages=messages,
                options={
                    "temperature": TEMPERATURE,
                    "num_ctx": CONTEXT_SIZE
                }
            )

            return response.message.content.strip()

        except Exception as error:
            print("\n[LOCAL AI ERROR]")
            print(error)
            return None
