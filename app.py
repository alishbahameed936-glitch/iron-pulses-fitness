
import streamlit as st
from search import SemanticSearch, load_products

st.set_page_config(
    page_title="IronPulse Fitness",
    page_icon="💪",
    layout="wide"
)

st.title("💪 IronPulse Fitness")
st.subheader("Hybrid Product Search")

st.write(
    "Find fitness products using keyword and meaning-based search."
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

    engine = get_engine()

    cache_key = (query.lower().strip(), 5)
    cache_used = cache_key in engine.cache

    with st.spinner("Searching products..."):
        results = engine.search(query, k=5)

    if cache_used:
        st.info("Cache Hit: Showing previously saved results.")
    else:
        st.info("Cache Miss: New search results calculated.")

    st.success(f"Found {len(results)} matching products")

    for product, score in results:

        with st.container(border=True):

            st.subheader(product["name"])

            st.write("**Category:**", product["category"])
            st.write("**Price:** Rs.", product["price"])
            st.write("**Description:**", product["description"])

            st.write(f"**Hybrid Score:** {score:.3f}")

else:
    st.info("Enter your fitness product requirement to search.")
