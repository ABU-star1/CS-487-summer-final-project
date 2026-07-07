from app.services.openai_service import OpenAIService

ai = OpenAIService()

print(

    ai.generate_restaurant_reason(

        "Girl & The Goat",

        "American",

        4.8,

        "Award-winning American cuisine."

    )

)