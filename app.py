# MiniStore - Demo E-commerce Website
# Built using Streamlit only

import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛒",
    layout="wide"
)

# -----------------------------
# Custom CSS Styling
# -----------------------------
st.markdown(
    """
    <style>
        /* Main background */
        .stApp {
            background-color: #f8f9fa;
        }

        /* Header styling */
        .main-title {
            font-size: 45px;
            font-weight: bold;
            color: #2c3e50;
        }

        .welcome-text {
            font-size: 20px;
            color: #555;
        }

        /* Product card styling */
        .product-card {
            background-color: white;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }

        .product-name {
            font-size: 22px;
            font-weight: bold;
            color: #34495e;
        }

        .price {
            font-size: 20px;
            color: #27ae60;
            font-weight: bold;
        }

        .category {
            color: #8e44ad;
            font-weight: bold;
        }

        .stButton button {
            background-color: #3498db;
            color: white;
            border-radius: 8px;
            width: 100%;
        }

        .stButton button:hover {
            background-color: #2980b9;
        }

    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# Product Database
# -----------------------------
products = [
    {
        "name": "Wireless Headphones",
        "price": 2999,
        "description": "Premium noise-cancelling wireless headphones with long battery life.",
        "category": "Electronics"
    },
    {
        "name": "Smart Watch",
        "price": 4999,
        "description": "Fitness tracking smartwatch with heart-rate monitoring.",
        "category": "Electronics"
    },
    {
        "name": "Running Shoes",
        "price": 2499,
        "description": "Comfortable lightweight shoes designed for daily running.",
        "category": "Fashion"
    },
    {
        "name": "Leather Backpack",
        "price": 1899,
        "description": "Stylish and durable backpack suitable for office and travel.",
        "category": "Fashion"
    },
    {
        "name": "Coffee Maker",
        "price": 3499,
        "description": "Automatic coffee machine for making delicious coffee at home.",
        "category": "Home Appliances"
    },
    {
        "name": "Gaming Keyboard",
        "price": 1599,
        "description": "RGB mechanical keyboard designed for gaming enthusiasts.",
        "category": "Gaming"
    }
]


# -----------------------------
# Session State for Cart
# -----------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []


# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🛒 MiniStore")

st.sidebar.subheader("Product Categories")

categories = [
    "All",
    "Electronics",
    "Fashion",
    "Home Appliances",
    "Gaming"
]

selected_category = st.sidebar.selectbox(
    "Choose Category",
    categories
)


st.sidebar.divider()

st.sidebar.subheader("Cart Summary")

st.sidebar.write(
    f"Items in cart: {len(st.session_state.cart)}"
)


if st.session_state.cart:
    total = sum(item["price"] for item in st.session_state.cart)

    st.sidebar.write("Products:")
    for item in st.session_state.cart:
        st.sidebar.write("•", item["name"])

    st.sidebar.success(
        f"Total: ₹{total}"
    )

else:
    st.sidebar.info(
        "Your cart is empty"
    )


# -----------------------------
# Homepage Section
# -----------------------------
st.markdown(
    "<div class='main-title'>🛍️ MiniStore</div>",
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='welcome-text'>
    Welcome to MiniStore! Explore premium products at affordable prices.
    Discover electronics, fashion, gaming accessories and home essentials.
    </div>
    """,
    unsafe_allow_html=True
)


st.write("")

st.subheader("⭐ Featured Products")


# -----------------------------
# Product Filtering
# -----------------------------
if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        product for product in products
        if product["category"] == selected_category
    ]


# -----------------------------
# Product Cards Using Columns
# -----------------------------
columns = st.columns(3)


for index, product in enumerate(filtered_products):

    with columns[index % 3]:

        st.markdown(
            f"""
            <div class="product-card">

            <div class="product-name">
            {product['name']}
            </div>

            <br>

            <div class="category">
            Category: {product['category']}
            </div>

            <br>

            <p>
            {product['description']}
            </p>

            <div class="price">
            ₹{product['price']}
            </div>

            </div>
            """,
            unsafe_allow_html=True
        )


        # Add product to cart button
        if st.button(
            f"Add {product['name']}",
            key=index
        ):
            st.session_state.cart.append(product)
            st.success(
                f"{product['name']} added to cart!"
            )


# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "© 2026 MiniStore | Demo E-commerce Application built with Streamlit"
)