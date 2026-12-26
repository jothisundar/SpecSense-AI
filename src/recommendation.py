import pandas as pd

from logger import get_logger

logger = get_logger(__name__)


def recommend_products(matched_products, requirements):
    logger.info("Starting product recommendation")

    if matched_products.empty:
        logger.warning("No matching products available")
        return matched_products.copy()

    matched = matched_products.copy()

    def calculate_score(row):
        text = " ".join([
            str(row["name"]),
            str(row["brand"]),
            str(row["description"]),
            str(row["specifications"]),
            str(row["features"])
        ]).lower()

        score = 0

        for term in requirements["must_have"]:
            if term.lower() in text:
                score += 5

        for term in requirements["preferences"]:
            if term.lower() in text:
                score += 3

        for brand in requirements["preferred_brands"]:
            if brand.lower() in str(row["brand"]).lower():
                score += 3

        if pd.notna(row["rating"]):
            score += float(row["rating"])

        return score

    matched["match_score"] = matched.apply(calculate_score, axis=1)

    ranked = matched.sort_values(
        by="match_score",
        ascending=False
    ).reset_index(drop=True)

    logger.info("Product recommendation completed")

    return ranked