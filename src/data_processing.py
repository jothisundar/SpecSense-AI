import pandas as pd
from pathlib import Path

from logger import get_logger

logger = get_logger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent

USER_CSV_PATH = PROJECT_ROOT / "data" / "user_profiles.csv"
PRODUCT_CSV_PATH = PROJECT_ROOT / "data" / "product_catalog.csv"


def load_datasets():
    try:
        logger.info("Loading datasets")

        users_df = pd.read_csv(USER_CSV_PATH)
        products_df = pd.read_csv(PRODUCT_CSV_PATH)

        logger.info("Datasets loaded successfully")

        # Normalize column names
        users_df.columns = (
            users_df.columns.str.strip().str.lower().str.replace(" ", "_")
        )
        products_df.columns = (
            products_df.columns.str.strip().str.lower().str.replace(" ", "_")
        )

        # Remove duplicates
        users_df = users_df.drop_duplicates(subset=["ser_id"])
        products_df = products_df.drop_duplicates(subset=["product_id"])

        # Convert numeric columns
        users_df["age"] = pd.to_numeric(users_df["age"], errors="coerce")
        users_df["budget"] = pd.to_numeric(users_df["budget_range"], errors="coerce")

        products_df["price"] = pd.to_numeric(products_df["price"], errors="coerce")
        products_df["rating"] = pd.to_numeric(products_df["rating"], errors="coerce")
        products_df["stock_count"] = pd.to_numeric(
            products_df["stock_count"], errors="coerce"
        )

        # Fill missing text values
        users_df = users_df.fillna({
            "gender": "", "income_level": "", "location": "",
            "interests": "", "preferences": "", "purchase_history": "",
            "tech_savviness": ""
        })

        products_df = products_df.fillna({
            "category": "", "name": "", "brand": "",
            "description": "", "specifications": "", "features": ""
        })

        # Remove invalid products
        products_df = products_df.dropna(
            subset=["product_id", "price", "stock_count"]
        )

        products_df = products_df[
            (products_df["price"] >= 0) &
            (products_df["stock_count"] >= 0)
        ].copy()

        logger.info("Dataset cleaning and preprocessing completed")

        return users_df, products_df

    except Exception:
        logger.exception("Error while loading or processing datasets")
        raise