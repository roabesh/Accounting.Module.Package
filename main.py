
from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

if __name__ == '__main__':
    print(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    employees_list = get_employees()
    if employees_list:
        calculate_salary(employees_list)
        
        print("\nEmployee Details:")
        for emp in employees_list:
            print(f"- {emp['name']} (Username: {emp['username']}), Salary: {emp['salary']}")

    print(f"End time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")