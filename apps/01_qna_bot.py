from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st


llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash")

st.title("QnA Bot")
st.markdown("Ask any question and get a direct answer from the AI. Type 'exit', 'quit', or 'bye' to end the session.")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for message in st.session_state.messages:
    if message["role"]=="user":
        st.chat_message("user").markdown(message["content"])
    else:
        st.chat_message("assistant").markdown(message["content"])

query = st.chat_input("Enter your question:")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)
    with st.spinner("Thinking..."):
        res=llm.invoke(query)
    st.chat_message("assistant").markdown(res.content[0]["text"])
    st.session_state.messages.append({"role": "assistant", "content": res.content[0]["text"]})



