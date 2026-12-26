
import sys
from pathlib import Path
import streamlit as st

# --------------------------------------------------
# 1. Path Normalization
# --------------------------------------------------

project_root = Path(__file__).resolve().parent.parent

if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))


# --------------------------------------------------
# 2. Imports
# --------------------------------------------------

from logger import get_logger

from src.data_processing import load_datasets
from src.user_profile import get_user_profile
from src.query_understanding import understand_query
from src.requirement_validation import validate_requirements
from src.product_matching import match_products
from src.recommendation import recommend_products
from src.gap_detection import detect_gaps
from src.explanation import generate_explanation


# --------------------------------------------------
# 3. Logger Configuration
# --------------------------------------------------

logger = get_logger(__name__)

logger.info("SpecSense AI application started")


# --------------------------------------------------
# 4. Streamlit Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="SpecSense AI",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ SpecSense AI")
st.subheader("AI-Based Product Recommendation System")


# --------------------------------------------------
# 5. Dataset Loading
# --------------------------------------------------

@st.cache_data
def get_data():
    logger.info("Loading datasets")
    return load_datasets()


try:
    users_df, products_df = get_data()

except Exception:
    logger.exception("Dataset loading failed")
    st.error("Unable to load datasets. Please check the logs.")
    st.stop()


# --------------------------------------------------
# 6. User Input
# --------------------------------------------------

user_id = st.text_input("Enter User ID")

user_query = st.text_area(
    "What product are you looking for?",
    placeholder="Example: I need a laptop under 60000 with 16GB RAM"
)


# --------------------------------------------------
# 7. Recommendation Workflow
# --------------------------------------------------

if st.button("Get Recommendations"):

    logger.info("Recommendation process started")

    if not user_id or not user_query:
        logger.warning("User ID or query is missing")
        st.warning("Please enter User ID and product requirements.")

    else:

        try:
            with st.spinner("Generating recommendations..."):

                # User Profile Retrieval
                logger.info("Retrieving user profile")

                user_profile = get_user_profile(
                    users_df, user_id
                )

                if user_profile is None:
                    logger.warning("User ID not found")
                    st.error("User ID not found.")

                else:

                    # Query Understanding
                    logger.info("Understanding user query")

                    requirements = understand_query(user_query)

                    # Requirement Validation
                    logger.info("Validating requirements")

                    validated = validate_requirements(
                        requirements, user_profile
                    )

                    # Product Matching
                    logger.info("Matching products")

                    matched = match_products(
                        products_df, validated
                    )

                    # Product Recommendation
                    logger.info("Ranking recommendations")

                    ranked = recommend_products(
                        matched, validated
                    )

                    # Gap Detection
                    logger.info("Detecting requirement gaps")

                    gaps = detect_gaps(
                        validated, matched
                    )


                    # ----------------------------------
                    # 8. Recommended Products
                    # ----------------------------------

                    st.header("Recommended Products")

                    if not ranked.empty:

                        top_products = ranked.head(5)

                        # Compact product table
                        display_columns = [
                            col for col in [
                                "product_id",
                                "name",
                                "category",
                                "brand",
                                "price",
                                "rating"
                            ]
                            if col in top_products.columns
                        ]

                        st.dataframe(
                            top_products[display_columns],
                            use_container_width=True,
                            hide_index=True
                        )

                        # Complete Product Details
                        st.subheader("Product Details")

                        for _, product in top_products.iterrows():

                            with st.expander(
                                f"{product['name']} - ₹{product['price']}"
                            ):

                                st.write("**Brand:**", product["brand"])
                                st.write("**Category:**", product["category"])

                                if "description" in product.index:
                                    st.write("**Description:**")
                                    st.write(product["description"])

                                if "specification" in product.index:
                                    st.write("**Specifications:**")
                                    st.write(product["specification"])

                                if "features" in product.index:
                                    st.write("**Features:**")
                                    st.write(product["features"])

                                if "rating" in product.index:
                                    st.write("**Rating:**", product["rating"])

                    else:
                        st.warning("No matching products found.")


                    # ----------------------------------
                    # 9. Gap Detection
                    # ----------------------------------

                    st.header("Gap Detection")

                    if gaps:

                        st.warning(
                            "Some mandatory requirements were not found."
                        )

                        st.markdown("**Missing Requirements:**")

                        for gap in gaps:
                            st.markdown(f"- {gap}")

                    else:
                        st.success(
                            "No gaps detected in the matched products."
                        )


                    # ----------------------------------
                    # 10. AI Explanation
                    # ----------------------------------

                    st.header("AI Explanation")

                    explanation = generate_explanation(
                        user_query,
                        ranked.head(5)
                    )

                    st.write(explanation)

                    logger.info(
                        "Recommendation process completed successfully"
                    )

        except Exception:
            logger.exception("Error in recommendation workflow")

            st.error(
                "Something went wrong. Please check the terminal logs."
            )
