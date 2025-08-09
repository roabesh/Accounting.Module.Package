# Проект "Бухгалтерия"

Это простой учебный проект, демонстрирующий основы работы с модулями, пакетами и внешними библиотеками в Python.

## Описание

Программа выполняет следующие действия:
1.  Загружает список сотрудников из открытого API [JSONPlaceholder](https://jsonplaceholder.typicode.com/users).
2.  Назначает каждому сотруднику случайную зарплату.
3.  Рассчитывает и выводит общую сумму зарплат.
4.  Выводит на экран детализированный список сотрудников с их зарплатами.

## Структура проекта

```
Accounting/
├── venv/                 # Виртуальное окружение
├── application/
│   ├── db/
│   │   └── people.py     # Модуль для получения данных о сотрудниках
│   └── salary.py         # Модуль для расчета зарплаты
├── main.py               # Основной файл для запуска программы
├── dirty_main.py         # Альтернативный запускающий файл с "грязным" импортом
└── requirements.txt      # Файл с зависимостями проекта
```

-   `main.py`: Основная точка входа. Управляет потоком данных: получает список сотрудников и передает его для расчета зарплаты.
-   `application/db/people.py`: Содержит функцию `get_employees()`, которая отправляет GET-запрос к API, получает список пользователей и назначает им зарплату.
-   `application/salary.py`: Содержит функцию `calculate_salary()`, которая принимает список сотрудников и суммирует их зарплаты.
-   `requirements.txt`: Содержит библиотеку `requests`, необходимую для выполнения HTTP-запросов.

## Как запустить

1.  **Клонируйте репозиторий:**
    ```bash
    git clone <URL вашего репозитория>
    cd Accounting
    ```

2.  **Создайте и активируйте виртуальное окружение:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
    *Для Windows используйте `venv\Scripts\activate`*

3.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Запустите программу:**
    ```bash
    python3 main.py
    ```

## Пример вывода

```
Start time: 2025-08-09 21:06:49
Successfully loaded 5 employees.
Total salary for all employees: 509481

Employee Details:
- Leanne Graham (Username: Bret), Salary: 132060
- Ervin Howell (Username: Antonette), Salary: 90034
- Clementine Bauch (Username: Samantha), Salary: 56317
- Patricia Lebsack (Username: Karianne), Salary: 89368
- Chelsey Dietrich (Username: Kamren), Salary: 141702
End time: 2025-08-09 21:06:50
```
*Примечание: значения зарплат и общая сумма будут меняться при каждом запуске, так как они генерируются случайно.*