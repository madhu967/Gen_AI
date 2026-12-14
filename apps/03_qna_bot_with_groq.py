### LLM
### Tool= Google Search Tool
## Agent
## Memory
# Streaming 
## Web Interface

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
import streamlit as st


llm=ChatGroq(model="openai/gpt-oss-20b")
search=GoogleSerperAPIWrapper()
tools=[search.run]
memory=MemorySaver()

agent=create_agent(
    model=llm,
    tools=tools,
    checkpointer=memory,
    system_prompt="You are a helpful assistant that can answer questions using Google Search. Use the search tool to find information and provide accurate answers.",
)

response=agent.invoke(
    {"messages":[{"role":"user","content":"Who is Pm of India?"}]    }, 
    {"configurable":{"thread_id":"1"}}
    )

print(response["messages"][-1].content)