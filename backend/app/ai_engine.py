
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile"
)

client = Groq(api_key=API_KEY) if API_KEY else None


def generate_recommendation(message, products):

    if not products:
        return (
            "Sorry! I could not find matching products. "
            "Try changing your budget or requirements."
        )

    product_data = []

    for p in products:
        product_data.append({
            "name": p.name,
            "brand": p.brand,
            "price": p.price,
            "rating": p.rating,
            "ram": p.ram,
            "storage": p.storage,
            "processor": p.processor
        })

    # Free fallback if API is unavailable
    if client is None:
        return (
            "I found matching products in our database. "
            "Please compare their specifications and prices below. "
            "AI explanation is currently unavailable."
        )

    system_prompt = """
    You are SmartCart AI, a helpful shopping assistant.

    Your job is to help users choose products.

    Rules:
    1. Recommend only products provided in the database.
    2. Never invent prices or specifications.
    3. Explain why a product matches the user's needs.
    4. Compare products when multiple options exist.
    5. Be friendly and concise.
    6. If no product is suitable, say so honestly.
    """

    user_prompt = f"""
    User request:
    {message}

    Available products:
    {product_data}

    Analyze the available products and recommend
    the most suitable options.
    """

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            temperature=0.3,
            max_completion_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:

        print("Groq API Error:", str(e))

        return (
            "Products were found successfully, but "
            "the AI service is temporarily unavailable. "
            "Please check the product details below."
        )
