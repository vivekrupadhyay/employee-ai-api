from dotenv import load_dotenv

load_dotenv()  # read GOOGLE_API_KEY from .env into the environment

from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)
prompt=ChatPromptTemplate.from_template(
    """
    You are an HR assistant.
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