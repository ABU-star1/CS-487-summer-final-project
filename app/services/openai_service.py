from openai import OpenAI
from config import Config


class OpenAIService:

    def __init__(self):

        self.client = OpenAI(
            api_key=Config.OPENAI_API_KEY
        )

    def generate_restaurant_reason(
        self,
        restaurant_name,
        cuisine,
        rating,
        description
    ):

        prompt = f"""
You are an AI restaurant recommendation assistant.

Restaurant Name:
{restaurant_name}

Cuisine:
{cuisine}

Rating:
{rating}/5

Description:
{description}

Write a recommendation in about 60-100 words.

Requirements:
- Natural English
- Friendly
- Mention why this restaurant is recommended
- Mention cuisine
- Mention rating
- No bullet points.
"""

        try:

            response = self.client.responses.create(

                model="gpt-4.1-mini",

                input=prompt

            )

            return response.output_text

        except Exception as e:

            return (
                "OpenAI Error: "
                + str(e)
            )