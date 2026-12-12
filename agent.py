from langchain.agents import create_agent
from langchain_core.messages import AIMessageChunk
from chains import llm
from tools import find_employee,employees_in_department,employees_salary_stats,all_departments

hr_agent=create_agent(
    llm,
    tools=[find_employee,employees_in_department,employees_salary_stats,all_departments],
    system_prompt=(
        "You are an HR assistant. Use the tools; never invent data. "
        "Never guess department names: call all_departments to get them."
    ),
)


def ask_agent(question: str) -> str:
    result = hr_agent.invoke({"messages": [{"role": "user", "content": question}]})
    return result["messages"][-1].text


async def stream_agent(question: str):
    """Yield the agent's answer text as it is generated (tool calls/results are skipped)."""
    async for token, _metadata in hr_agent.astream(
        {"messages": [{"role": "user", "content": question}]},
        stream_mode="messages",
    ):
        if isinstance(token, AIMessageChunk) and token.text:
            yield token.text
