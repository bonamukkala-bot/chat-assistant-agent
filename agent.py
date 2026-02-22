import os
import sys
from dotenv import load_dotenv

# 2026 Standard Imports
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langchain.agents import create_agent

# Load environment variables (GROQ_API_KEY and TAVILY_API_KEY)
load_dotenv()

# 1. Setup the Groq Model
# Llama 3.3 70B is currently the best 'versatile' model on Groq's free tier
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7
)

# 2. Setup Tools
# Using the updated langchain-tavily package
search_tool = TavilySearch(max_results=3)
tools = [search_tool]

# 3. Create the Agent
# We use 'system_prompt' which is the standard 1.x keyword
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""You are a helpful research assistant. 
    Always search when needed. Provide clear, cited answers."""
)

def run_default():
    print("--- Groq-Powered Research Assistant Ready ---\n")
    query = "what is ai"

    
    try:
        # Standard message-based invocation
        result = agent.invoke({"messages": [("user", query)]})
        
        print(f"Query: {query}\n")
        print(f"Answer:\n{result['messages'][-1].content}")
    except Exception as e:
        print(f"Error: {e}")

def run_interactive():
    print("Interactive Mode (type 'exit' to quit)\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit", "bye"]:
            break
        try:
            result = agent.invoke({"messages": [("user", user_input)]})
            print(f"\nAgent:\n{result['messages'][-1].content}\n")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        run_interactive()
    else:
        run_default()