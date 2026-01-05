# AI Code Generation Agent (LangGraph + Groq)

This project is an AI-powered coding agent that can **plan, architect, and generate complete software projects** from a single natural language prompt.

The agent follows a multi-step workflow:
1. **Planner** – Understands the user request and creates a structured project plan  
2. **Architect** – Breaks the plan into concrete implementation tasks  
3. **Coder** – Writes full, production-ready code files step by step  

---

## 🚀 Features

- Generates complete frontend projects from a single prompt
- Supports calculator, todo apps, and generic web apps
- Multi-agent workflow using **LangGraph**
- Uses **Groq GPT-OSS-120B** for fast inference
- Automatically creates folders and files
- Generates HTML/CSS/JS or React + Vite projects

---

## 🛠 Tech Stack

- Python
- LangGraph
- LangChain
- Groq API
- Pydantic
- Vite + React (for generated projects)

---

## 📂 Project Structure

```text
agent/
  graph.py        # LangGraph workflow (planner → architect → coder)
  prompts.py      # Prompt templates
  states.py       # Pydantic state models
  tools.py        # File system tools

generated_project/
  index.html / src/
  styles.css
  script.js / React components
  README.md
```


▶️ How to Run
    1. Activate virtual environment
    .\.venv\Scripts\Activate.ps1

    2. Create .env file
    GROQ_API_KEY=your_api_key_here

    3. Run the agent
    python main.py


    Example prompt:

    Build a simple todo web app


The generated project will be created inside the generated_project/ folder.

📌 Notes

Generated code may require minor manual fixes depending on prompt complexity

This project focuses on agent orchestration, not UI polish


---

✅ **Now you can directly commit and push to GitHub.**  
This README is **professional, clear, and resume-safe**.

If you want next:
- GitHub repo name suggestion  
- Resume bullet point  
- Project description for LinkedIn  

Just say the word 🚀
