from dotenv import load_dotenv
load_dotenv()

### db llm tools create agent system_prompt

from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain.agents import create_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit

db=SQLDatabase.from_uri("sqlite:///my_tasks.db")

print("Db Created Successfully")
