
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="SmartCart AI",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 SmartCart AI")
st.subheader("Your Personal AI Shopping Assistant")
st.caption("Find products, compare prices and get smart recommendations.")

# Sidebar
st.sidebar.title("🔍 Product Filters")

category = st.sidebar.selectbox(
    "Select Category",
    ["All", "Laptop", "Mobile","Tablet", "Headphone",]
)

budget = st.sidebar.number_input(
    "Maximum Budget (₹)",
    min_value=0,
    value=50000,
    step=1000
)

if st.sidebar.button("Search Products"):
    params = {"max_price": budget}

    if category != "All":
        params["category"] = category.lower()

    try:
        response = requests.get(
            f"{API_URL}/products/search",
            params=params,
            timeout=10
        )
        response.raise_for_status()
        products = response.json()

        st.subheader("🛍️ Matching Products")

        if products:
            for product in products:
                with st.container(border=True):
                    st.write(f"### {product['name']}")
                    st.write(f"Brand: {product['brand']}")
                    st.write(f"Price: ₹{product['price']:,.0f}")
                    st.write(f"Rating: ⭐ {product['rating']}")
                    st.write(f"RAM: {product['ram']}")
                    st.write(f"Storage: {product['storage']}")
                    st.write(f"Processor: {product['processor']}")
        else:
            st.info("No matching products found.")

    except requests.RequestException as e:
        st.error(f"Backend connection error: {e}")

st.divider()

# Chatbot
st.subheader("💬 Chat with SmartCart AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input(
    "Example: Suggest a laptop under 50000"
)

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    try:
        response = requests.post(
            f"{API_URL}/chat",
            json={"message": user_input},
            timeout=60
        )
        response.raise_for_status()
        data = response.json()

        answer = data.get("answer", "No recommendation available.")

        with st.chat_message("assistant"):
            st.write(answer)

            st.write("### Recommended Products")

            for product in data.get("products", []):
                st.write(
                    f"**{product['name']}** — "
                    f"₹{product['price']:,.0f} | "
                    f"⭐ {product['rating']}"
                )

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

    except requests.RequestException as e:
        st.error(f"Could not connect to backend: {e}")
