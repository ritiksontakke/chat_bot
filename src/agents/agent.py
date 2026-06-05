from langchain.agents import create_agent
from langchain_core.utils.uuid import uuid7
from langgraph.checkpoint.memory import InMemorySaver
from src.agents.tool import get_ticket_details
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

model =ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
agent = create_agent(
    model=model,
    tools=[get_ticket_details],
    checkpointer=InMemorySaver(),
)