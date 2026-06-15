# MiniStore AI Support Chatbot
# Powered by OpenAI API


import streamlit as st
from openai import OpenAI



# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="MiniStore AI Support",
    page_icon="💬"
)


st.title("💬 MiniStore AI Support Assistant")


st.write(
"""
Welcome to MiniStore Support.

I can help you with:
- Products
- Orders
- Delivery
- Refunds
- Returns
- Payments

"""
)



# ---------------------------------
# OpenAI Client
# ---------------------------------

client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"]
)



# ---------------------------------
# Store Product Catalog
# ---------------------------------

products = """

MiniStore Product Catalog:

1. Wireless Headphones
   Category: Electronics
   Price: ₹2999
   Description:
   Premium noise cancelling wireless headphones
   with long battery life.

2. Smart Watch
   Category: Electronics
   Price: ₹4999
   Description:
   Fitness smartwatch with health tracking features.

3. Running Shoes
   Category: Fashion
   Price: ₹2499
   Description:
   Lightweight comfortable running shoes.

4. Leather Backpack
   Category: Fashion
   Price: ₹1899
   Description:
   Premium backpack suitable for travel and office.

5. Coffee Maker
   Category: Home Appliances
   Price: ₹3499
   Description:
   Automatic coffee maker for home use.

6. Gaming Keyboard
   Category: Gaming
   Price: ₹1599
   Description:
   RGB mechanical keyboard for gamers.

"""



# ---------------------------------
# System Prompt
# ---------------------------------

SYSTEM_PROMPT = f"""

You are MiniStore AI Support Assistant.

Your role:
You are a professional customer support representative
for MiniStore e-commerce website.

You can ONLY answer questions related to:

- MiniStore products
- Product availability
- Product details
- Orders
- Order status
- Delivery
- Shipping
- Refunds
- Returns
- Payment methods


Store Information:

{products}


Rules:

1. Be polite, professional and helpful.

2. Use the product catalog above when answering
   product questions.

3. Do not invent products or prices.

4. If you don't know something about MiniStore,
   clearly say you do not have that information.

5. Do not answer unrelated questions
   like coding, politics, personal advice,
   entertainment or general knowledge.

6. For unrelated questions reply:

"Sorry, I can only help with MiniStore
products, orders, delivery, refunds,
returns and payments. How can I assist
you with your MiniStore order today?"

7. Keep responses concise and customer friendly.

"""



# ---------------------------------
# Chat History
# ---------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []



# ---------------------------------
# Display Previous Chats
# ---------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])




# ---------------------------------
# User Input
# ---------------------------------

user_input = st.chat_input(
    "Ask MiniStore Support..."
)



if user_input:


    # Add user message

    st.session_state.messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )


    with st.chat_message("user"):

        st.write(user_input)



    # Prepare messages for OpenAI

    messages = [

        {
            "role":"system",
            "content":SYSTEM_PROMPT
        }

    ]


    messages.extend(
        st.session_state.messages
    )



    # ---------------------------------
    # OpenAI API Call
    # ---------------------------------

    try:

        response = client.chat.completions.create(

            model="gpt-4.1-mini",

            messages=messages,

            temperature=0.3

        )


        assistant_reply = (
            response
            .choices[0]
            .message
            .content
        )



    except Exception as e:

        assistant_reply = (
            "Sorry, I am currently unable "
            "to process your request."
        )



    # Save assistant response

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":assistant_reply
        }
    )



    with st.chat_message("assistant"):

        st.write(assistant_reply)