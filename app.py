import streamlit as st

from chatbot import chatbot_response, is_ext_msg

st.set_page_config(
    page_title = "My AI Chatbot",
    page_icon ="🤖",
    layout="centered"
)

with st.sidebar:
    st.title("🤖 About Chatbot")
    st.write("This is a Python-based Rule-Based Chatbot.")

    st.subheader("Available Topics")

    st.write("1. Greetings")
    st.write("2. Personal Introduction")
    st.write("3. Education and Career")
    st.write("4. General Knowledge")

    st.write("---")
    st.caption("Developed using Python and Streamlit")

st.title("🤖 My AI Chatbot")
st.write("Hello! Welcome to my chatbot. Ask me anything!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if len(st.session_state.messages) == 0:
        st.subheader("💬 Try asking me:")
        st.write("1. What is Python?")
        st.write("2. What is Machine Learning?")
        st.write("3. What is the capital of India?")
        st.write("4. Who developed Python?")

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
user_msg = st.chat_input("Type your message here...")

if user_msg:

    # Display user message
    with st.chat_message("user"):
        st.write(user_msg)

     # Save user message
    st.session_state.messages.append({
         "role" : "user", "content" : user_msg
     })

    # Generate chatbot response
    if is_ext_msg(user_msg):
        bot_response = "Goodbye! Have a nice day."
    elif user_msg.strip() == "":
        bot_response = "Please enter something."
        print(bot_response)
    else:
        bot_response = chatbot_response(user_msg)

    # Display chatbot response
    with st.chat_message("assistant"):
        st.write(bot_response)

    # Save chatbot response
    st.session_state.messages.append({
        "role":"assistant", "content" : bot_response
    })


if len(st.session_state.messages) > 0:
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
