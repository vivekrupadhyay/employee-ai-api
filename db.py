import pyodbc

def get_connection():
    con=pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=DESKTOP-TTIT412;"
        "DATABASE=EmployeeDB;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    return con