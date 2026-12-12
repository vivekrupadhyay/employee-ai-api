from pydantic import BaseModel


class Employee(BaseModel):
    id:int
    name:str
    department:str
    salary:float
    email:str
    designation:str

class EmployeeDraft(BaseModel):
    name:str
    department:str
    salary:float
    email:str
    designation:str
