from langchain_core.tools import tool
from repository.employee_repository import(
    search_by_name, list_by_department,salary_stats,list_departments
)

@tool
def find_employee(name:str)-> list[dict]:
    """ find employees whose name contains the given text.
    Returns id, name, department, designation."""
    return search_by_name(name)

@tool
def employees_in_department(department:str)->list[dict]:
    """ List employees in a department."""
    return list_by_department(department)

@tool
def employees_salary_stats(department:str)->dict:
    """Average,min and max salary for a department."""
    return salary_stats(department)

@tool
def all_departments() -> list[dict]:
    """List every department in the company with its employee count.
    Use this for questions about departments, or to find the exact department name."""
    return list_departments()
