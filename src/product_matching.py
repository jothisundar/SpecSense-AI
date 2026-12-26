from logger import get_logger

logger = get_logger(__name__)


def match_products(products_df, requirements):
    logger.info("Starting product matching")

    matched = products_df[
        products_df["stock_count"] > 0
    ].copy()

    category = requirements.get("category")

    if category:
        matched = matched[
            matched["category"].str.lower() == category.lower()
        ]

    budget = requirements.get("max_budget")

    if budget is not None:
        matched = matched[
            matched["price"] <= float(budget)
        ]

    logger.info("Product matching completed: %s products found", len(matched))

    return matched.reset_index(drop=True)