# 🛍️ SpecSense AI
### AI-Based Product Recommendation System

SpecSense AI is a Generative AI-powered product recommendation system that understands user requirements, identifies suitable products, detects missing requirements, and generates personalized product recommendations with AI-generated explanations.

The system uses **Google Gemini API** to understand natural language queries and provide meaningful product recommendations based on user preferences, budget, and product specifications.

## 🚀 Features

- **User Profile Retrieval:** Retrieves user information from the user profile dataset.
- **Query Understanding:** Uses Google Gemini to understand natural language product requirements.
- **Requirement Extraction:** Extracts product category, budget, preferred brands, mandatory requirements, and preferences.
- **Requirement Validation:** Validates extracted requirements and uses the user's profile budget when needed.
- **Product Matching:** Filters products based on category, budget, and stock availability.
- **Product Recommendation:** Ranks matching products based on requirement matching and product ratings.
- **Gap Detection:** Identifies mandatory requirements that are not found in the matched product information.
- **AI Explanation:** Generates explanations for recommended products using Gemini.
- **Streamlit Interface:** Provides a simple and interactive web application.

## 🏗️ Project Architecture

```text
SpecSense-AI/
│
├── data/
│   ├── user_profile.csv
│   └── product_catalogue.csv
│
├── experiments/
│   └── workflow.ipynb
│
├── output/
│   └── app.log
│
├── src/
│   ├── __init__.py
│   ├── data_processing.py
│   ├── user_profile.py
│   ├── query_understanding.py
│   ├── requirement_validation.py
│   ├── product_matching.py
│   ├── recommendation.py
│   ├── gap_detection.py
│   └── explanation.py
│
├── streamlit/
│   ├── __init__.py
│   └── app.py
│
├── config.py
├── logger.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 🔄 Workflow

1. User enters their User ID and product requirements.
2. System retrieves the user's profile.
3. Gemini understands the user query.
4. Product requirements are extracted and validated.
5. Products are filtered based on category, budget, and availability.
6. Matching products are ranked based on their relevance.
7. Gap Detection identifies missing mandatory requirements.
8. Gemini generates explanations for the recommended products.
9. Results are displayed through the Streamlit application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | Natural language understanding and AI explanations |
| Pandas | Dataset loading and preprocessing |
| Streamlit | Web application interface |
| Python Logging | Application monitoring and debugging |
| Jupyter Notebook | Experimentation and development |

## 📂 Dataset

The project uses two CSV datasets.

**1. User Profile Dataset**

Contains user information such as:

- User ID
- Age
- Gender
- Income Level
- Location
- Interest
- Preference
- Budget
- Purchase History
- Tech Savviness

**2. Product Catalogue Dataset**

Contains product information such as:

- Product ID
- Category
- Product Name
- Brand
- Price
- Description
- Specification
- Features
- Rating
- Stock Count

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/jothisundar/SpecSense-AI.git
```

### Step 2: Navigate to the project directory

```bash
cd SpecSense-AI
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Gemini API Key

Create a `.env` file in the project root directory.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL_NAME=your_gemini_model_name
```

Update the Gemini model name in `config.py` with a model available to your API key.

### Step 6: Add datasets

Place the following CSV files inside the `data/` directory:

- `user_profiles.csv`
- `product_catalog.csv`

## 📸 Application Screenshots

### Recommended Products
![Recommended Products](screenshots/recommended_products.png)

### Gap Detection and AI Explanation
![Gap Detection](screenshots/explanation_gap_detection.png)

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["User Input<br/>User ID + Product Query"]
    B["User Profile Retrieval"]
    C["Query Understanding<br/>Gemini API"]
    D["Requirement Extraction"]
    E["Requirement Validation"]
    F["Product Matching"]
    G["Recommendation Engine"]
    H["Gap Detection"]
    I["AI Explanation<br/>Gemini API"]
    J["Final Output<br/>Streamlit UI"]

    A --> B
    A --> C
    B --> E
    C --> D
    D --> E
    E --> F
    F --> G
    F --> H
    G --> I
    H --> J
    I --> J
```
