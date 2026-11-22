import ollama
from config import MODEL_NAME, JARVIS_PERSONALITY


class Brain:

    def __init__(self):

        self.messages = [
            {
                "role": "system",
                "content": JARVIS_PERSONALITY
            }
        ]

    def ask(self, question):

        self.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        try:

            response = ollama.chat(
                model=MODEL_NAME,
                messages=self.messages,
                options={
                    "temperature": 0.4,
                    "num_predict": 120,
                    "num_ctx": 2048
                }
            )

            answer = response["message"]["content"]

            self.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            return answer

        except Exception as e:

            print("Brain Error:",e)
            return "Sorry Vaibhavi, my AI module is unavailable."