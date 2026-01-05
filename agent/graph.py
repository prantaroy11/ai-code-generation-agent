from dotenv import load_dotenv
import json
import os

load_dotenv()

from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END

from agent.prompts import *
from agent.states import *
from agent.tools import read_file, write_file, list_files, get_current_directory


llm = ChatGroq(model="openai/gpt-oss-120b")


def planner_agent(state: dict) -> dict:
    user_prompt = state["user_prompt"]
    prompt = planner_prompts(user_prompt) + """
Return ONLY valid JSON in this schema:
{
  "name": string,
  "description": string,
  "techstack": string,
  "features": list[string],
  "files": list[string]
}
"""
    resp = llm.invoke(prompt)
    plan_data = json.loads(resp.content)
    plan = Plan(**plan_data)
    return {"plan": plan}


def architect_agent(state: dict) -> dict:
    plan: Plan = state["plan"]
    prompt = architect_prompt(plan.model_dump_json()) + """
Return ONLY valid JSON in this schema:
{
  "implementation_steps": [
    {
      "filepath": string,
      "task_description": string
    }
  ]
}
"""
    resp = llm.invoke(prompt)
    data = json.loads(resp.content)
    task_plan = TaskPlan(**data)
    return {"task_plan": task_plan, "current_step_idx": 0}


def coder_agent(state: dict) -> dict:
   
    coder_state: CoderState = state.get("coder_state")
    if coder_state is None:
        coder_state = CoderState(
            task_plan=state["task_plan"],
            current_step_idx=0
        )

    task_plan = coder_state.task_plan
    idx = coder_state.current_step_idx

   
    if idx >= len(task_plan.implementation_steps):
        return {
            "coder_state": coder_state,
            "status": "DONE"
        }

   
    step = task_plan.implementation_steps[idx]

   
    existing = read_file.run(step.filepath)

    
    system_prompt = coder_system_prompt()

    user_prompt = f"""
ENGINEERING TASK:
{step.task_description}

TARGET FILE:
{step.filepath}

EXISTING FILE CONTENT:
{existing}

STRICT OUTPUT RULES (MANDATORY):
- Respond with ONLY valid file content
- Do NOT use markdown
- Do NOT use ``` backticks
- Do NOT explain anything
- Write the COMPLETE file
"""

   
    resp = llm.invoke(system_prompt + "\n" + user_prompt)
    code = resp.content

    
    review_prompt = f"""
    You wrote the following code for {step.filepath}.

    REVIEW IT AGAINST THE SPEC.
    If ANY rule is violated, FIX IT.

    Return ONLY corrected full file content.

    CODE:
    {code}
    """

    review_resp = llm.invoke(system_prompt + "\n" + review_prompt)
    final_code = review_resp.content

    write_file.run({
        "path": step.filepath,
        "content": final_code
    })


    print(f"✔ Written: {step.filepath}")

    
    coder_state.current_step_idx += 1

    return {
        "coder_state": coder_state
    }





graph = StateGraph(dict)

graph.add_node("planner", planner_agent)
graph.add_node("architect", architect_agent)
graph.add_node("coder", coder_agent)

graph.add_edge("planner", "architect")
graph.add_edge("architect", "coder")


graph.add_conditional_edges(
    "coder",
    lambda s: "END" if s.get("status") == "DONE" else "coder",
    {
        "END": END,
        "coder": "coder"
    }
)


graph.set_entry_point("planner")
agent = graph.compile()


