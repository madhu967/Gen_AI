from dotenv import load_dotenv
load_dotenv()  

from langchain_community.document_loaders import PyPDFDirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI,GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_community.vectorstores import InMemoryVectorStore
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
import os
import streamlit as st

### data in st session

if "document_uploaded" not in st.session_state:
    st.session_state.document_uploaded = False

if "agent" not in st.session_state:
    st.session_state.agent = None

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []


def process_document(path):

    ##loading the documents
    loader=PyPDFDirectoryLoader(path)
    docs=loader.load()



    ##splitting the documents into chunks
    splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
    docs=splitter.split_documents(documents=docs)


    ##creating the embeddings
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001"
    )

    ##creating the vectorstore
    vector_db = InMemoryVectorStore.from_documents(
        documents=docs, embedding=embeddings
    )

    ## creating the agent - tool llm prompt
    llm=ChatGroq(model="openai/gpt-oss-20b")

    @tool
    def retrieve_context(query:str):

        """ Retrieves relevant context from the vector store based on the query. """
        context=""

        docs=vector_db.similarity_search(query=query,k=3)
        for doc in docs:
            context+=doc.page_content+ "\n"

        return context


    system_prompt = """You are a medical assistant. You will be provided with a query and relevant context from a medical report. Use the context to answer the query accurately and concisely. If the context does not contain enough information, respond with 'Insufficient information in the context to answer the query.'"""


    memory=InMemorySaver()

    agent=create_agent(
        model=llm,
        tools=[retrieve_context],
        system_prompt=system_prompt,
        checkpointer=memory
    )

    st.session_state.agent = agent
    st.session_state.document_uploaded = True
    

# while True:
#     query=input("Enter your query: ")
#     if query.lower() in ["exit", "quit"]:
#         print("Exiting the agent. Goodbye!")
#         break
#     response=agent.invoke({"messages":[{"role":"user","content":query}]},
#                           {"configurable":{"thread_id":1}})
#     result=response["messages"][-1].content
#     print(f"Agent response: {result}")


### Upload ui
if not st.session_state.document_uploaded:
    uploaded=st.file_uploader(label="Upload a PDF document", type=["pdf"],accept_multiple_files=True)
    if uploaded:
        with st.spinner("Processing the document..."):
            path="./doc_files/"
            os.makedirs(path, exist_ok=True)
            for file in uploaded:
                with open(path+file.name,"wb") as f:
                    f.write(file.getvalue())
            process_document(path)
            st.rerun()




## Chat ui
if st.session_state.document_uploaded and st.session_state.agent:
    for message in st.session_state.messages:
        if message["role"]=="user":
            st.chat_message("user").markdown(message["content"])
        else:
            st.chat_message("assistant").markdown(message["content"])
    query=st.chat_input("Ask a question about the uploaded document:")
    if query:
        st.session_state.messages.append({"role":"user","content":query})
        st.chat_message("user").markdown(query)
        response=st.session_state.agent.invoke({"messages":[{"role":"user","content":query}]},
                                              {"configurable":{"thread_id":1}})
        answer=response["messages"][-1].content
        st.chat_message("assistant").markdown(answer)