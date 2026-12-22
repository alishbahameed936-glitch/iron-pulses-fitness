
import streamlit as st
from search import SemanticSearch, load_products

st.set_page_config(
    page_title="IronPulse Fitness",
    page_icon="💪",
    layout="wide"
)

st.title("💪 IronPulse Fitness")
st.subheader("Meaning-Based Product Search")

st.write(
    "Find fitness products by describing what you need."
)

@st.cache_resource
def get_engine():
    products = load_products()
    return SemanticSearch(products)

query = st.text_input(
    "What are you looking for?",
    placeholder="Example: something to help my knees"
)

if query.strip():

    with st.spinner("Searching products..."):
        engine = get_engine()
        results = engine.search(query, k=5)

    st.success(f"Found {len(results)} matching products")

    for product, score in results:

        with st.container(border=True):

            st.subheader(product["name"])

            st.write("**Category:**", product["category"])
            st.write("**Price:** Rs.", product["price"])
            st.write("**Description:**", product["description"])

            st.write(
                f"**Similarity Score:** {score:.3f}"
            )

else:
    st.info("Enter your fitness product requirement to search.")
