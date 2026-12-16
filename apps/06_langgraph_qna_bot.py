from dotenv import load_dotenv
load_dotenv()


from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
from typing import Annotated

class ChatState(BaseModel):
    messages:Annotated[list,add_messages]

llm=ChatGroq(model="openai/gpt-oss-20b")

def chatbotNode(state:ChatState) -> ChatState:
    response=llm.invoke(state.messages)
    state.messages.append(response)
    return state

memory=InMemorySaver()


graph=StateGraph(ChatState)
graph.add_node("chatBot",chatbotNode)
graph.add_edge(START,"chatBot")
graph.add_edge("chatBot",END)

graph=graph.compile(checkpointer=memory)



from IPython.display import Image
Image(graph.get_graph().draw_mermaid_png())

config={"configurable":{"thread_id":"my-bot-1"}}

while True:
    user_input=input("User: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

    res=graph.invoke({"messages":[{"role":"user","content":user_input}]}, config=config)
    ans=res["messages"][-1].content
    print(f"Bot: {ans}")