# 🚀 Enterprise Multi-Agent REST Engine

A production-grade, stateful multi-agent system built with **LangGraph**, **FastAPI**, and **SQLite Persistence**. Features dynamic supervisor routing, safe mathematical tool execution (`numexpr`), strict Pydantic input validation, and thread-based memory checkpointing.

🔗 **Live Deployment**: *Deploying on Render (Link Updating...)*

---

## 📌 Project Overview: What Was Built & Why?

### 🎯 What is this project?
This project is a **Production-Grade Stateful Multi-Agent System** designed to orchestrate complex enterprise LLM workflows. Unlike simple linear LLM scripts, this engine runs on a structured **LangGraph State Machine**. It dynamically analyzes user prompts, delegates tasks to specialized agents (Coder or Researcher), executes custom tools safely, and synchronizes conversational state to a persistent database.

### 💡 Core Problems Solved
1. **Context Collapse in Standard LLMs:** Standard API calls operate statelessly and lose conversational context between requests. This engine utilizes an **SQLite Checkpointer (`SqliteSaver`)** to maintain stateful multi-turn threads across application restarts.
2. **Dynamic Task Routing:** Single-prompt approaches struggle with multifaceted queries. This system implements a **Supervisor Node** that evaluates intent and routes tasks to either a Python development node (`Coder Agent`) or a technical context node (`Researcher Agent`).
3. **LLM Code Execution Vulnerabilities:** Replacing unsafe `eval()` execution patterns, this engine integrates the **`numexpr` parsing engine** to evaluate dynamic mathematical expressions securely within a sandboxed environment.
4. **Production Readiness & System Quality:** Primitive scripts cannot scale in production environments. This repository implements strict **Pydantic Validation**, **Automated pytest suites**, **Structured Logging**, and **Docker Containerization**.

---

## 🏛️ System Architecture

```text
                 +-------------------+
                 |    User / API     |
                 +---------+---------+
                           |
                           v
                 +-------------------+
                 |    Supervisor     |
                 +----+---------+----+
                      |         |
           +----------+         +----------+
           v                               v
    +--------------+                +--------------+
    | Coder Agent  |                |  Researcher  |
    +------+-------+                +------+-------+
           |                               |
           +---------------+---------------+
                           |
                           v
                   +---------------+
                   | Custom Tools  |
                   +---------------+
                           |
                           v
             +---------------------------+
             | SQLite Memory Checkpointer |
             +---------------------------+