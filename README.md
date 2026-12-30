# IronPulse Fitness Store

## Project Overview

IronPulse Fitness is a Python-based fitness product catalogue and search application. It generates sample fitness products and allows users to search for products using keyword-based and AI-powered meaning-based search.

## Task 1: Product Catalogue Generation

- Generates 60 sample fitness products.
- Stores product information in a JSON file.
- Includes product names, categories, descriptions, prices and tags.
- Uses Python to generate sample product data.
 - Generated product data is stored in products.json for searching and displaying products.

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
- test_queries.json - Contains 20 customer queries and expected relevant products.
- evaluate_search.py - Runs search relevance tests and calculates scores.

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

Alishba Hameed






## Task 4: Search Relevance Evaluation

### 1. Overview

A relevance test set was created to evaluate the IronPulse Fitness semantic product search system. A total of 20 realistic customer queries were tested. Each query has two expected relevant products.

The evaluation script runs every query through the hybrid search engine and checks whether the expected products appear in the top 5 results.

### 2. Test Results

| # | Customer Query | Expected | Found | Score |
|---|---|---:|---:|---:|
| 1 | Something to help my knees | 2 | 2 | 100% |
| 2 | I need a bag for the gym | 2 | 2 | 100% |
| 3 | Bands for strength training | 2 | 2 | 100% |
| 4 | A comfortable mat for stretching | 2 | 2 | 100% |
| 5 | Gloves for lifting weights | 2 | 2 | 100% |
| 6 | Bottle for mixing protein drinks | 2 | 2 | 100% |
| 7 | Weights for home workouts | 2 | 2 | 100% |
| 8 | Rope for cardio exercise | 2 | 2 | 100% |
| 9 | Support for my wrists during lifting | 2 | 2 | 100% |
| 10 | Bottle to keep me hydrated | 2 | 2 | 100% |
| 11 | Tool for muscle recovery and massage | 2 | 2 | 100% |
| 12 | Support for my ankles during exercise | 2 | 2 | 100% |
| 13 | Equipment for building strength | 2 | 1 | 50% |
| 14 | Something to carry my gym clothes | 2 | 2 | 100% |
| 15 | Non slip surface for yoga | 2 | 2 | 100% |
| 16 | Improve my grip in the gym | 2 | 2 | 100% |
| 17 | Portable bottle for workout drinks | 2 | 2 | 100% |
| 18 | Equipment for skipping and cardio | 2 | 2 | 100% |
| 19 | Muscle stretching and recovery tool | 2 | 2 | 100% |
| 20 | Protection for knees during gym training | 2 | 2 | 100% |

### 3. Overall Evaluation

| Metric | Result |
|---|---:|
| Total Queries | 20 |
| Expected Products | 40 |
| Relevant Products Found | 39 |
| Overall Relevance Score | 97.50% |

**Scoring Formula:**

Relevance Score = (Relevant Products Found / Expected Products) × 100

Overall Score = (39 / 40) × 100 = 97.50%

### 4. Example Results

- "Something to help my knees" returned both expected knee support products (100%).
- "I need a bag for the gym" returned both expected gym bags (100%).
- "Equipment for building strength" returned one of two expected products (50%).

### 5. Evaluation Script

The evaluation was performed using `evaluate_search.py`.

To run the evaluation again, use:

```bash
python evaluate_search.py
```
## Installation and Setup

1. Install the required packages:
   pip install -r requirements.txt

2. Run the application:
   streamlit run app.py
The script reads test queries from `test_queries.json`, runs each query through the hybrid search engine, checks the top 5 results, and calculates individual and overall relevance scores.

### 6. Conclusion

The search system achieved an overall relevance score of 97.50% across 20 test queries. It successfully retrieved 39 out of 40 expected relevant products in the top 5 results.

One expected product was not found for the query "Equipment for building strength". This shows that the search system performs well on this test set but still has room for improvement.
## Limitations
- This application uses generated sample product data.
- Search results may not always be accurate.
- This application does not provide medical advice.

## Live App
https://iron-pulses-fitness-myq74p9znsoqd9pdfhl4y5.streamlit.app
## Installation and Setup

1. Clone the repository:
```bash
git clone https://github.com/alishbahameed936-glitch/iron-pulses-fitness.git
```

2. Open the project folder:
```bash
cd iron-pulses-fitness
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
streamlit run app.py
```
## Final Deployment and Search Limitations

### Live Application
[Open IronPulse Fitness App](https://iron-pulses-fitness-myq74p9znsoqd9pdfhl4y5.streamlit.app/)

### Deployment Testing
The application was successfully deployed on Streamlit Community Cloud.

The following searches were tested successfully:
- something to help my knees
- protein for muscle building
- fitness equipment for home workout

### Additional Limitation
A search for protein for muscle building may return protein shaker bottles instead of protein powder. This shows that search results may not always match the exact user requirement.
