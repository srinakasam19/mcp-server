# MCP Multi-Server AI Agent System

An AI agent system built using MCP (Model Context Protocol), LangChain, LangGraph, and Groq LLMs that dynamically connects multiple MCP servers and performs intelligent tool calling.

## 🚀 Features

- Multi-server MCP architecture
- Dynamic tool orchestration
- Math MCP server using STDIO transport
- Weather MCP server using Streamable HTTP transport
- LangChain agent integration
- Groq LLM support
- Async execution
- Modular and extensible architecture

---

# 🏗️ Architecture

Frontend/User Query
        ↓
LLM Agent (Groq)
        ↓
LangChain Agent
        ↓
MCP Client
   ↙         ↘
Math Server   Weather Server
(STDIO)       (HTTP)

---

# 🛠️ Tech Stack

- Python
- MCP (Model Context Protocol)
- FastMCP
- LangChain
- LangGraph
- Groq API
- AsyncIO

---

# 📂 Project Structure

```bash
.
├── client.py
├── mathserver.py
├── weather.py
├── .env
├── requirements.txt
└── README.md