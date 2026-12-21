import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()


def run_query(sql, params=None, fetch=False):
    """fetch=True возвращает строки, иначе количество изменённых строк."""
    conn = psycopg2.connect(
        dbname="examen2",
        user="postgres",
        password=os.getenv("PASSWORD_DB"),
        host="localhost",
        port="5432",
    )
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                return cur.fetchall() if fetch else cur.rowcount
    finally:
        conn.close()


def add_employee(first_name, last_name, email, phone_number, hire_date,
                 job_id, salary, commission, department_id):
    run_query(
        """
        INSERT INTO employees (first_name, last_name, email, phone_number,
            hire_date, job_id, salary, commission_percentage, department_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (first_name, last_name, email, phone_number, hire_date,
         job_id, salary, commission, department_id),
    )


def show_employees():
    return run_query(
        """
        SELECT id, first_name, last_name, email, phone_number,
            hire_date, job_id, salary, commission_percentage, department_id
        FROM employees ORDER BY id
        """,
        fetch=True,
    )


def find_employee(employee_id):
    rows = run_query(
        """
        SELECT id, first_name, last_name, email, phone_number,
            hire_date, job_id, salary, commission_percentage, department_id
        FROM employees WHERE id = %s
        """,
        (employee_id,),
        fetch=True,
    )
    return rows[0] if rows else None


def update_employee(employee_id, first_name, last_name, email, phone_number,
                    hire_date, job_id, salary, commission, department_id):
    changed = run_query(
        """
        UPDATE employees SET first_name = %s, last_name = %s, email = %s,
            phone_number = %s, hire_date = %s, job_id = %s, salary = %s,
            commission_percentage = %s, department_id = %s
        WHERE id = %s
        """,
        (first_name, last_name, email, phone_number, hire_date,
         job_id, salary, commission, department_id, employee_id),
    )
    return changed > 0


def delete_employee(employee_id):
    return run_query("DELETE FROM employees WHERE id = %s", (employee_id,)) > 0