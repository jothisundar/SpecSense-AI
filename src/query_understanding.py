import json

from config import client, GEMINI_MODEL_NAME
from logger import get_logger

logger = get_logger(__name__)


def understand_query(query):
    logger.info("Starting query understanding")

    prompt = f"""
    Extract product requirements from this query:
    {query}

    Return only valid JSON with these fields:
    {{
        "category": null,
        "max_budget": null,
        "preferred_brands": [],
        "must_have": [],
        "preferences": []
    }}

    Rules:
    - Do not invent requirements.
    - Use null if category or budget is not mentioned.
    - Separate mandatory requirements from preferences.
    """

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=prompt,
            config={"response_mime_type": "application/json"}
        )

        requirements = json.loads(response.text)

        logger.info("Query understanding completed")

        return requirements

    except Exception:
        logger.exception("Error during query understanding")
        raise