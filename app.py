import streamlit as st
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from dotenv import load_dotenv

# Load keys
load_dotenv()

st.set_page_config(page_title="Charan's AI Insights", page_icon="🤖")
st.title("🤖 AI Research Assistant")

# Initialize the Agent (Only once per session)
if "agent" not in st.session_state:
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)
    search_tool = TavilySearch(max_results=3)
    st.session_state.agent = create_agent(
        model=llm,
        tools=[search_tool],
        system_prompt="You are a helpful assistant. Use search when needed."
    )

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("What would you like to research today?"):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Agent Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking and searching..."):
            try:
                # We pass the full history to the agent
                result = st.session_state.agent.invoke({"messages": [("user", prompt)]})
                response = result["messages"][-1].content
                st.markdown(response)
                # Save assistant response
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Error: {e}")