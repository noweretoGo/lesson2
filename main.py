import psycopg2

from connection import (add_employee, delete_employee, find_employee,
                        show_employees, update_employee)

LABELS = (
    "Имя", "Фамилия", "Email", "Телефон", "Дата найма (ГГГГ-ММ-ДД)",
    "ID должности", "Зарплата", "Комиссия (0-99.99)", "ID отдела",
)


def input_data(old=None):
    """Пустой ввод: NULL при добавлении, старое значение при изменении."""
    data = []
    for i, label in enumerate(LABELS):
        current = old[i] if old else None
        hint = f" [{current}]" if current is not None else ""
        text = input(f"{label}{hint}: ").strip()
        data.append(text or current)
    return data


def print_employee(employee):
    print(f"\nID: {employee[0]}")
    for label, value in zip(LABELS, employee[1:]):
        print(f"  {label}: {value if value is not None else '-'}")


while True:
    print("\n1) Добавить  2) Показать всех  3) Найти по ID")
    print("4) Обновить  5) Удалить        0) Выход")
    choice = input("Выбор: ").strip()

    try:
        match choice:
            case "1":
                add_employee(*input_data())
                print("Сотрудник добавлен.")

            case "2":
                for employee in show_employees():
                    print_employee(employee)

            case "3":
                employee = find_employee(int(input("ID: ")))
                if employee:
                    print_employee(employee)
                else:
                    print("Сотрудник не найден.")

            case "4":
                employee_id = int(input("ID: "))
                employee = find_employee(employee_id)
                if employee:
                    print("Enter без текста оставит старое значение.")
                    update_employee(employee_id, *input_data(employee[1:]))
                    print("Данные обновлены.")
                else:
                    print("Сотрудник не найден.")

            case "5":
                if delete_employee(int(input("ID: "))):
                    print("Сотрудник удалён.")
                else:
                    print("Сотрудник не найден.")

            case "0":
                break

            case _:
                print("Нет такого пункта.")

    except ValueError:
        print("ID должен быть целым числом.")
    except psycopg2.Error as error:
        print(f"Ошибка базы данных: {error}")