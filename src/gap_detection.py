from logger import get_logger

logger = get_logger(__name__)


def detect_gaps(requirements, matched_products):
    logger.info("Starting gap detection")

    gaps = []

    available_text = " ".join(
        matched_products[
            ["name", "description", "specifications", "features"]
        ].fillna("").astype(str).values.flatten()
    ).lower()

    for term in requirements["must_have"]:
        if term.lower() not in available_text:
            gaps.append(term)

    if gaps:
        logger.warning("Missing requirements detected: %s", gaps)
    else:
        logger.info("No requirement gaps detected")

    return gaps