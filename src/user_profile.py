from logger import get_logger

logger = get_logger(__name__)


def get_user_profile(users_df, user_id):
    logger.info("Retrieving user profile")

    user = users_df[
        users_df["ser_id"].astype(str) == str(user_id)
    ]

    if user.empty:
        logger.warning("User ID not found")
        return None

    logger.info("User profile retrieved successfully")

    return user.iloc[0].to_dict()