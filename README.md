# My MCP Agent App

An experimental AI agent web application built using Streamlit, powered by the Lastmile AI `mcp-agent` framework and the Anthropic Claude API via the Model Context Protocol (MCP).

## Prerequisites

Before running this project, ensure you have the following installed on your Windows machine:
* **Python 3.11+** (Added to your system PATH)
* **Git** (For version control)

---

## Installation & Setup

Follow these steps to set up the project environment on your local machine.

### 1. Open the Project Directory
Open your Windows Command Prompt (`cmd`) or PowerShell and navigate to your project folder:
```bash
cd C:\Users\user\my-mcp-agent-app
```

### 2. Set Up a Virtual Environment (Recommended)
Create and activate an isolated Python environment to keep your dependencies clean:
```bash
# Create the environment
python -m venv .venv

# Activate the environment
.venv\Scripts\activate
```

### 3. Install Dependencies via Pip
Install Streamlit, the `mcp-agent` SDK, and all other required packages using your configuration file:
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Never hardcode your Anthropic API Key in the source files. 

1. Create a file named `.env` in your root directory.
2. Add your secret key inside it:
   ```env
   ANTHROPIC_API_KEY=your-sk-ant-api-key-here
   ```

---

## How to Run the Project

Follow these exact steps whenever you want to boot up the Streamlit web dashboard:

### Step 1: Open Terminal and Activate Environment
Open Command Prompt (`cmd`) or PowerShell and ensure your environment is active:
```bash
cd C:\Users\user\my-mcp-agent-app
.venv\Scripts\activate
```
*(Your command line prompt will display `(.venv)` at the beginning, confirming it is active).*

### Step 2: Load the API Key (Windows Env Setup)
Load your Anthropic API key into your current terminal session so Streamlit can read it:

* **If using Command Prompt (`cmd`):**
  ```cmd
  set ANTHROPIC_API_KEY=your-sk-ant-api-key-here
  ```
* **If using PowerShell:**
  ```powershell
  \$env:ANTHROPIC_API_KEY="your-sk-ant-api-key-here"
  ```

### Step 3: Launch the Streamlit Web Server
Run the following command to start the application frontend:
```bash
python -m streamlit run app.py
```
*(Your web browser should automatically pop open to `http://localhost:8501` displaying your user interface).*

---

## Development & Git Security

To ensure your private credentials are never exposed to public repositories, this project enforces file blocking rules. 

A `.gitignore` file is active in the root folder tracking exclusions for:
* `.env` credentials files
* `__pycache__/` runtime fragments
* `.venv/` localized environment builds

### Making Commit Adjustments
To save changes locally to your Git log:
```bash
git add .
git commit -m "Your descriptive commit message"
```
## System Architecture & End-to-End Flow
This application coordinates three separate technical layers: the User Interface (Streamlit), the Core Agent Lifecycle Framework (`mcp-agent`), and the LLM Orchestrator (Anthropic Claude API).

[ User UI ] ──(Streamlit Session)──> [ core_agent.py ] ──(MCP Server Protocol)──> [ Context Tools ]││└─────────────(Async Loop)────────────┼──(Secure Token)──> [ Anthropic Claude API ]

 The Lifecycle Flow: Step-by-Step[Terminal Command] 
       │
       ▼
 1. app.py (Entry) ────>  2. core_agent.py (Build)
       │                         │
       │                         ▼
       │                  • Creates MCPApp context
       │                  • Instantiates Agent 
       │                         │
       ▼                         │
 3. app.py (Runtime) <───────────┘
       │
       ├─► Streamlit UI Renders
       ├─► Event Loop Starts (`asyncio.run`)
       ├─► Context Opens (`async with app.run()`)
       │
       ▼
 4. User Interaction (Loop)
       │
       ▼
 5. App Shutdown (Exit) ──> Releases Server Sockets
1. The Entry Point (app.py - Startup)

When you run python -m streamlit run app.py, Streamlit initializes its web server and executes app.py from top to bottom.Imports Layer: The script imports streamlit to handle UI elements and asyncio because the mcp-agent backend relies on asynchronous Python features to stream data.The Bridge Call: It executes from core_agent import initialize_testing_agent, app. This instantly pauses app.py for a brief split-second to run the logic inside core_agent.py.

2. The Setup Phase (core_agent.py)
   This file acts as the architect. It creates the agent and prepares the connection rules, but does not start chatting yet.app = MCPApp(name="..."): This instantiates the core container object. It acts as the local orchestrator, preparing the system to spin up sub-processes or handle incoming/outgoing JSON-RPC tool schemas.def initialize_testing_agent(): When called by the frontend, this function instantiates the Agent object from the SDK. It bundles together:The system instructions (how the AI should behave).The target model layout.Internal mechanisms that seek out the ANTHROPIC_API_KEY system environment variable to authorize connection handshakes.
3. The Runtime Engine (app.py - Core Execution)
   Control returns to app.py to draw the webpage and open a communication channel.UI Rendering: Code snippets like st.title() and st.chat_input() render the graphical components onto your browser window at localhost:8501.The Async Bridge (asyncio.run(main())): Streamlit is inherently synchronous, but mcp-agent is asynchronous. This command spins up a temporary background worker loop so they can talk to each other without freezing your browser window.The Context Manager (async with app.run() as agent_app:): This is a critical safety valve. The async with syntax tells Python: "Open up all necessary network sockets, connect to any registered local or remote MCP servers, and keep them alive while this block is running."
5. The Interaction Loop (User Input)
   The app sits silently until you interact with it.User Input: You type a message into st.chat_input(). Streamlit catches the string, detects a state change, and immediately re-runs app.py from top to bottom to update the UI.Token Handshake: Inside the active app.run() context block, the agent passes your text prompt to the Anthropic API.Tool Evaluation & Reply: If Claude requests a tool execution, mcp-agent runs it in the background, passes the data back to Claude, and streams the final text blocks into Streamlit's st.write() modules line-by-line.
   6. The Exit Point (app.py - Shutdown)
   7. When you close your browser or hit Ctrl + C in your Windows command prompt:Context Collapse: Python drops out of the async with app.run() block.Cleanup Handshake: The __aexit__ function inside the MCPApp object triggers automatically. It systematically kills any running background server sub-processes, tears down open network ports, flushes out lingering memory caches, and safely exits back to your clean Windows terminal.
