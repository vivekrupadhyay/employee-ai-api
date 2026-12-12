from dotenv import load_dotenv

load_dotenv()  # read GOOGLE_API_KEY from .env into the environment

from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

from models import EmployeeDraft

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)
prompt=ChatPromptTemplate.from_template(
    """
    You are an HR assistant.
    Rules:
    1. Never invent employee information.
    2. Use database functions to retrieve information.
    3. If an employee is not found, say so.
    4. Do not generate SQL queries.
    5. Do not modify employee records.
    6. Answer only what the user asks.
    7. Do not reveal salary unless specifically asked.
    8. Do not reveal email unless specifically asked.
    9. Keep answers concise.
    10. Do not provide additional employee information.
    11. Return clear and concise answers.
    Employee Data:
    {employee_data}
    Question:

{question}
    """
)
employee_chain = (
        prompt
        | llm
        | StrOutputParser()
)

extract_chain = (
    ChatPromptTemplate.from_template("Extract employee details from:\n{text}")
    | llm.with_structured_output(EmployeeDraft)
)
