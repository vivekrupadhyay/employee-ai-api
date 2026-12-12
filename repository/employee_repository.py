from db import get_connection

def get_all_employees():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""select Id,[Name],Department,Salary,Email,Designation from Employees""")
    rows=cursor.fetchall()
    result=[]
    for row in rows:
        result.append(
            {
                "id":row.Id,
                "name":row.Name,
                "department":row.Department,
                "salary":row.Salary,
                "email":row.Email,
                "designation":row.Designation

            }
        )
    conn.close()
    return result

def _query(sql, *params):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(sql, *params)
        columns = [c[0].lower() for c in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        conn.close()


def search_by_name(name: str):
    # Salary and email are deliberately not returned to the LLM.
    return _query(
        "SELECT Id, [Name], Department, Designation FROM Employees WHERE [Name] LIKE ?",
        f"%{name}%",
    )


def list_by_department(department: str):
    return _query(
        "SELECT Id, [Name], Department, Designation FROM Employees WHERE Department = ?",
        department,
    )


def salary_stats(department: str):
    rows = _query(
        "SELECT COUNT(*) AS employee_count, AVG(Salary) AS avg_salary, "
        "MIN(Salary) AS min_salary, MAX(Salary) AS max_salary "
        "FROM Employees WHERE Department = ?",
        department,
    )
    return rows[0]


def list_departments():
    return _query(
        "SELECT Department, COUNT(*) AS employee_count "
        "FROM Employees GROUP BY Department ORDER BY Department"
    )
