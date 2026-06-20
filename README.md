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
[ User UI ] ──(Streamlit Session)──> [ core_agent.py ] ──(MCP Server Protocol)──> [ Context Tools ]│                                     │└─────────────(Async Loop)────────────┼──(Secure Token)──> [ Anthropic Claude API ]
