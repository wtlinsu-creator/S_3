from employee import Employee
from manager import Manager


def print_separator():
    print("=" * 80)


def print_employee_info(person, index):
    print(f"\n{index}. {person}")

    monthly_salary = person.calculate_monthly_salary()
    bonus = person.calculate_bonus()
    total = monthly_salary + bonus

    print(f"   Місячна зарплата: {monthly_salary:.2f} грн")
    print(f"   Бонус: {bonus:.2f} грн")
    print(f"   Загалом до виплати: {total:.2f} грн")

    if isinstance(person, Manager):
        print(f"   {person.generate_report()}")


def main():
    print_separator()
    print("СИСТЕМА УПРАВЛІННЯ СПІВРОБІТНИКАМИ ТА МЕНЕДЖЕРАМИ")
    print_separator()

    print("\n1. СТВОРЕННЯ СПІВРОБІТНИКІВ:\n")

    emp1 = Employee(
        name="Іван Петренко",
        salary=15000,
        days_worked=22,
        bonus_percent=10
    )

    emp2 = Employee(
        name="Марія Коваленко",
        salary=18000,
        days_worked=20,
        bonus_percent=15
    )

    emp3 = Employee(
        name="Олександр Сидоренко",
        salary=12000,
        days_worked=25,
        bonus_percent=5
    )

    print(f"   Створено співробітника: {emp1.name}")
    print(f"   Створено співробітника: {emp2.name}")
    print(f"   Створено співробітника: {emp3.name}")

    print("\n2. СТВОРЕННЯ МЕНЕДЖЕРІВ:\n")

    mgr1 = Manager(
        name="Павленко Дмитро",
        salary=25000,
        days_worked=22,
        subordinates_count=5,
        bonus_percent=20
    )

    mgr2 = Manager(
        name="Тетяна Шевченко",
        salary=28000,
        days_worked=21,
        subordinates_count=8,
        bonus_percent=25
    )

    print(f"   Створено менеджера: {mgr1.name} ({mgr1.subordinates_count} підлеглих)")
    print(f"   Створено менеджера: {mgr2.name} ({mgr2.subordinates_count} підлеглих)")

    print("\n")
    print_separator()
    print("3. СПИСОК ВСІХ СПІВРОБІТНИКІВ:")
    print_separator()

    all_staff = [emp1, emp2, emp3, mgr1, mgr2]

    for i, person in enumerate(all_staff, 1):
        print_employee_info(person, i)

    print("\n")
    print_separator()
    print("4. ДЕМОНСТРАЦІЯ ІНКАПСУЛЯЦІЇ (ГЕТЕРИ/СЕТЕРИ):")
    print_separator()

    print(f"\nПоточна зарплата {emp1.name}: {emp1.salary} грн")
    print("Підвищуємо зарплату через сетер...")
    emp1.salary = 16500
    print(f"Нова зарплата через гетер: {emp1.salary} грн")

    print(f"\nПоточний відсоток бонусу {mgr1.name}: {mgr1.bonus_percent}%")
    print("Збільшуємо бонус через сетер...")
    mgr1.bonus_percent = 25
    print(f"Новий відсоток бонусу: {mgr1.bonus_percent}%")

    print("\n")
    print_separator()
    print("5. ДЕМОНСТРАЦІЯ ПОЛІМОРФІЗМУ:")
    print_separator()

    print("\nВикликаємо метод calculate_bonus() для різних типів об'єктів:\n")

    # Для співробітника
    print(f"Співробітник {emp1.name}:")
    print(f"   Базовий бонус: {emp1.calculate_bonus():.2f} грн")

    print(f"\nМенеджер {mgr1.name}:")
    base = (mgr1.salary / 100) * mgr1.bonus_percent
    management = mgr1.subordinates_count * Manager.PREMIUM_SIZE
    total_bonus = mgr1.calculate_bonus()
    print(f"   Базовий бонус: {base:.2f} грн")
    print(f"   Премія за підлеглих: {management:.2f} грн")
    print(f"   Загальний бонус: {total_bonus:.2f} грн")

    print("\n")
    print_separator()
    print("6. ЗАГАЛЬНА СТАТИСТИКА:")
    print_separator()

    total_to_pay = sum(p.calculate_monthly_salary() + p.calculate_bonus()
                       for p in all_staff)

    print(f"\nВсього співробітників: {len(all_staff)}")
    print(f"З них менеджерів: {sum(1 for p in all_staff if isinstance(p, Manager))}")
    print(f"З них звичайних співробітників: {sum(1 for p in all_staff if not isinstance(p, Manager))}")
    print(f"\nЗагальна сума до виплати: {total_to_pay:.2f} грн")

    print("\n")
    print_separator()
    print("ДЕМОНСТРАЦІЮ ЗАВЕРШЕНО!")
    print_separator()
    print()


if __name__ == "__main__":
    main()
