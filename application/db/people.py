import requests
import random

def get_employees():
    try:
        response = requests.get('https://jsonplaceholder.typicode.com/users')
        response.raise_for_status()  # Проверка на ошибки HTTP
        employees_data = response.json()
        
        # Для простоты возьмем только 5 сотрудников
        employees = employees_data[:5]

        # Назначим каждому случайную зарплату
        for employee in employees:
            employee['salary'] = random.randint(50000, 150000)
            
        print(f"Successfully loaded {len(employees)} employees.")
        return employees

    except requests.exceptions.RequestException as e:
        print(f"Error loading employees: {e}")
        return []