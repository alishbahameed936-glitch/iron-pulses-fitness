# IronPulse Fitness Store

## Project Overview

IronPulse Fitness is a Python-based fitness product catalogue and search application. It generates sample fitness products and allows users to search for products using keyword-based and AI-powered meaning-based search.

## Task 1: Product Catalogue Generation

- Generates 60 sample fitness products.
- Stores product information in a JSON file.
- Includes product names, categories, descriptions, prices and tags.
- Uses Python to generate sample product data.

## Task 2: Semantic Product Search

- Uses AI embeddings for meaning-based product search.
- Uses the Sentence Transformers library.
- Uses the all-MiniLM-L6-v2 model.
- Converts product descriptions into embeddings.
- Compares user search queries with product embeddings.
- Uses cosine similarity to find relevant products.
- Displays the top 5 matching products with similarity scores.
- Provides a simple Streamlit web interface.

## Task 3: Hybrid Search and Caching

- Combines keyword search and semantic search.
- Matches user search terms with product names, descriptions, categories and tags.
- Uses AI embeddings to understand the meaning of user queries.
- Combines keyword and semantic scores to rank products.
- Uses a weighted ranking formula:
  - 40% Keyword Score
  - 60% Semantic Score
- Displays the top 5 matching products with hybrid scores.
- Implements in-memory caching to save previous search results.
- Uses Streamlit caching to reuse the search engine.
- Displays Cache Hit and Cache Miss messages.

## Technologies Used

- Python
- JSON
- Sentence Transformers
- NumPy
- Streamlit
- Visual Studio Code
- Git and GitHub

## Project Files

- generate_products.py - Generates sample fitness products.
- display_products.py - Displays product information.
- products.json - Stores the sample product catalogue.
- search.py - Contains the hybrid search engine.
- semantic_search.py - Provides a standalone semantic search program.
- app.py - Runs the Streamlit web application.
- make_report.py - Report generation script.
- requirements.txt - Project dependencies.
- README.md - Project documentation.

## How to Run

### Step 1: Install Dependencies

```bash
python -m pip install sentence-transformers streamlit numpy
```

### Step 2: Generate Products

```bash
python generate_products.py
```

### Step 3: Run the Search Website

```bash
python -m streamlit run app.py
```

### Step 4: Open the Website

Open the following address in your browser:

http://localhost:8501

### Step 5: Search for Products

Try these example searches:

- something to help my knees
- gym bag
- water bottle for gym
- comfortable shoes for exercise
- equipment for strength training

The system displays the five matching products with their names, categories, prices, descriptions and hybrid scores.

## Hybrid Search and Caching

The hybrid search system combines keyword matching and semantic similarity to find relevant fitness products.

Keyword search identifies matching words in product information, while semantic search understands the meaning of the user's query.

The two scores are combined to calculate a final hybrid score.

The application also uses in-memory caching. When a user repeats the same search, previously calculated results are returned from the cache instead of performing the search calculations again.

- Cache Miss: A new search is calculated and saved.
- Cache Hit: Previously saved search results are returned.

The cache remains available while the application is running and resets when the search engine is restarted.

## Task 3 Testing

The hybrid search and caching features were tested using different fitness-related queries.

| Test ID | Test Description | Result |
|---|---|---|
| T3-01 | Knee Support Search | PASS |
| T3-02 | Gym Bag Search | PASS |
| T3-03 | Water Bottle Search | PASS |
| T3-04 | Comfortable Shoes Search | PARTIAL |
| T3-05 | Repeated Search / Cache Hit | PASS |

The caching test confirmed that repeating the same search returned previously saved results.

The comfortable shoes query returned a Yoga Mat as its first result, so further improvement in search relevance is required.

## Limitations

- The catalogue contains generated sample products only.
- Search results depend on the quality of product descriptions and embeddings.
- Similarity and hybrid scores do not guarantee correctness.
- The project does not use real customer or product data.
- The application requires an internet connection when downloading the model for the first time.
- In-memory search caching resets when the application restarts.

## Sample Data

All products in this project are generated sample data. They are not real products or customer records.

## Author

IronPulse Fitness Store Project