
from google import genai
from google.genai import errors
from dotenv import load_dotenv
import os
import time

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


class EmailAssistant:

    def generate_email(self, purpose, recipient, tone, points):

        prompt = f"""
        You are a professional AI Email Writing Assistant.

        Write a complete, well-structured email.

        Purpose: {purpose}
        Recipient: {recipient}
        Tone: {tone}
        Important Points: {points}

        Requirements:
        1. Generate a meaningful subject.
        2. Include an appropriate greeting.
        3. Write a detailed email body.
        4. Maintain the requested tone.
        5. Include a professional closing.
        6. Avoid unnecessary repetition.

        Return the complete email.
        """

        print("\nGemini is generating your email...\n")

        for attempt in range(4):

            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

                return response.text

            except errors.ServerError:

                if attempt == 3:
                    print("Gemini server is still unavailable.")
                    return "Please try again later."

                wait_time = 5 * (2 ** attempt)

                print(
                    f"Server busy. Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)
