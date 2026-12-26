from logger import get_logger

logger = get_logger(__name__)


def validate_requirements(requirements, user_profile):
    logger.info("Validating requirements")

    requirements = requirements.copy()

    if requirements.get("max_budget") is None and user_profile:
        requirements["max_budget"] = user_profile.get("budget")

    for field in ["preferred_brands", "must_have", "preferences"]:
        requirements[field] = requirements.get(field) or []

    if requirements["max_budget"] is not None:
        requirements["max_budget"] = float(requirements["max_budget"])

        if requirements["max_budget"] < 0:
            logger.warning("Invalid negative budget")
            raise ValueError("Budget cannot be negative")

    logger.info("Requirement validation completed")

    return requirements