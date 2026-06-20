import streamlit as nn
import streamlit as st
import asyncio
import os
from anthropic import Anthropic
from core_agent import initialize_testing_agent

st.set_page_config(page_title="AI Test Automation Studio", page_icon="🤖", layout="wide")

st.title("🤖 AI Test Automation Studio")
st.caption("Powered by your local Model Context Protocol (MCP) configuration engine")

# Ensure API Key is available in the local application layer
if "ANTHROPIC_API_KEY" not in os.environ and "OPENAI_API_KEY" not in os.environ:
    st.warning("⚠️ Please make sure your LLM API Environment keys are exported in your terminal session before launching.")

# Initialize the persistent session agent engine
if "qa_agent" not in st.session_state:
    with st.spinner("Reading configuration and initializing local MCP tool servers..."):
        try:
            st.session_state.qa_agent = initialize_testing_agent()
            st.success("✅ Connected to your automation workflows successfully!")
        except Exception as e:
            st.error(f"Failed to bootstrap MCP servers: {e}")

# Session state management for tracking visual logs
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! I am ready to trigger your test cases. What workflow should we run today?"}]

# Render previous chat history segments onto the screen layout
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Async loop processing block to manage agent stream triggers
async def run_agent_workflow(prompt_input):
    agent = st.session_state.qa_agent
    # Dispatches the task to the agent orchestrator holding your local tools
    response = await agent.run(prompt_input)
    return response

# Handle incoming user commands
if user_prompt := st.chat_input("e.g., Run regression suite or Check web UI for signup errors..."):
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)
        
    with st.chat_message("assistant"):
        with st.spinner("Agent running test workflows & using tool packages..."):
            # Run the async core process inside Streamlit application cycles
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            agent_output = loop.run_until_complete(run_agent_workflow(user_prompt))
            
            # Show output
            st.markdown(agent_output)
            st.session_state.messages.append({"role": "assistant", "content": agent_output})
            import os


#'''export ANTHROPIC_API_KEY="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"'''