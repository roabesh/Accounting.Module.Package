
def calculate_salary(employees):
    if not employees:
        print("No employee data to calculate salary.")
        return

    total_salary = sum(employee.get('salary', 0) for employee in employees)
    print(f"Total salary for all employees: {total_salary}")