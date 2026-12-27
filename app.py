
import streamlit as st
import json
import asyncio
from pydantic_ai import Agent
from pydantic_ai.models.groq import GroqModel
from pydantic_ai.providers.groq import GroqProvider

with open("knowledge_base.json", "r") as f:
    knowledge_base = json.load(f)

st.title("🍽️ Saffron Courtyard")
st.subheader("AI Restaurant Assistant")
st.write("Welcome! Ask me anything about our restaurant.")

api_key = st.text_input("Enter Groq API Key", type="password")

question = st.text_input("Ask your question")

if st.button("Ask AI"):
    if not api_key or not question:
        st.warning("Please enter API key and question.")
    else:
        model = GroqModel(
            "openai/gpt-oss-20b",
            provider=GroqProvider(api_key=api_key)
        )

        agent = Agent(
            model,
            system_prompt=f"""
            You are the AI assistant of Saffron Courtyard.
            Use this knowledge base:
            {json.dumps(knowledge_base)}
            Answer politely and accurately.
            Never invent information.
            """
        )

        with st.spinner("Thinking..."):
            result = asyncio.run(agent.run(question))

        st.success(result.output)
