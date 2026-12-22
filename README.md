# IronPulse Fitness Store

## Project Overview

IronPulse Fitness Store is a sample fitness product catalogue and semantic search project built using Python.

The project generates 75 sample fitness products and provides a meaning-based search system that helps users find products by describing what they need.

## Features

### Task 1: Sample Product Catalogue
- Generates 75 sample fitness products.
- Stores products in products.json.
- Displays product names, categories, descriptions, prices and tags.

### Task 2: Semantic Product Search
- Uses AI embeddings for meaning-based product search.
- Uses the Sentence Transformers library.
- Uses the all-MiniLM-L6-v2 model.
- Converts product descriptions into embeddings.
- Compares user search queries with product embeddings.
- Uses cosine similarity to find relevant products.
- Displays the top 5 matching products with similarity scores.
- Provides a simple Streamlit web interface.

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
- search.py - Contains the semantic search engine.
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

### Step 3: Run Semantic Search Website

```bash
python -m streamlit run app.py
```

### Step 4: Open the Website

Open the following address in your browser:

http://localhost:8501

### Step 5: Search for Products

Try these example searches:

- something to help my knees
- bag for the gym
- something for muscle recovery
- equipment for strength training

The system displays the five most similar products with their names, categories, prices and similarity scores.

## Semantic Search Model

The project uses the all-MiniLM-L6-v2 model from Sentence Transformers.

Product information and user queries are converted into numerical embeddings. Cosine similarity is used to compare them and return the most relevant products.

## Testing

The semantic search system was tested using different fitness-related queries.

The search successfully returned relevant products such as knee support, gym bags and recovery equipment.

## Limitations

- The catalogue contains generated sample products only.
- Search results depend on the quality of product descriptions and embeddings.
- Similarity scores indicate semantic similarity, not guaranteed correctness.
- The project does not use real customer or product data.
- The application requires an internet connection when downloading the model for the first time.

## Sample Data

All products in this project are generated sample data. They are not real products or customer records.

## Author

IronPulse Fitness Store Project
