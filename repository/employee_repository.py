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