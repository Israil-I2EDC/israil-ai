import streamlit as st
from openai import OpenAI

# 1. Page Configuration
st.set_page_config(page_title="Israil AI", page_icon="🤖")

# 2. Title and Styling
st.title("🤖 Chat with Israil")
st.markdown("Welcome! My name is **Israil**. How can I help you today?")

# 3. Sidebar for API Key (keeps it secure)
api_key = st.sidebar.text_input("Enter OpenAI API Key", type="password")

# 4. Initialize Chat History
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "system", "content": "You are a helpful AI assistant named Israil. You are friendly and concise."}
    ]

# 5. Display Chat History
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# 6. Handling User Input
if prompt := st.chat_input("Type your message here..."):
    if not api_key:
        st.info("Please add your OpenAI API key in the sidebar to continue.")
        st.stop()

    # Client setup
    client = OpenAI(api_key=api_key)

    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response from Israil
    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model="gpt-3.5-turbo", # Or gpt-4o
            messages=st.session_state.messages,
            stream=True,
        )
        response = st.write_stream(stream)
    
    # Add assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": response})