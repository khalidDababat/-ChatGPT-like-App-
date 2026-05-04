import streamlit as st
#from openai import OpenAI

from google import genai



st.title("ChatGPT")

# Set OpenAI API key from Streamlit secrets
#client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
client = genai.Client(api_key=st.secrets["OPENAI_API_KEY"])

# Set a default model
if "openai_model" not in st.session_state:
    st.session_state["openai_model"] = "gpt-3.5-turbo"

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("ask me anything!"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt) 


    # Display assistant response in chat message container
    with st.chat_message("assistant"):
      
        response = ""
        try:      
           response = client.models.generate_content(
           model="gemini-3-flash-preview",
           contents=prompt,
           )
   

           st.markdown(response.text)


        except Exception as e:
               st.error(f"Error: {e}")
    st.session_state.messages.append({"role": "assistant", "content": response})

