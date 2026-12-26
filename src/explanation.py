import json

from config import client, GEMINI_MODEL_NAME
from logger import get_logger

logger = get_logger(__name__)


def generate_explanation(query, recommendations):
    logger.info("Generating AI explanation")

    if recommendations.empty:
        logger.warning("No products available for explanation")
        return "No matching products found for your requirements."

    product_details = recommendations[
        ["name", "brand", "price", "rating", "features"]
    ].to_dict(orient="records")

    prompt = f"""
    You are a product recommendation assistant.

    User Query: {query}

    Recommended Products:
    {json.dumps(product_details, default=str)}

    Explain why these products are recommended.
    Mention their important features and trade-offs.
    Use only the provided product information.
    """

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=prompt
        )

        logger.info("AI explanation generated successfully")

        return response.text

    except Exception:
        logger.exception("Error generating AI explanation")
        raise