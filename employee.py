
class Employee:
    def __init__(self, name, salary, days_worked, bonus_percent=0):
        self._name = name
        self._salary = salary
        self._days_worked = days_worked
        self._bonus_percent = bonus_percent

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not isinstance(value, str):
            raise ValueError("Ім'я має бути непорожнім рядком")
        self._name = value

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Зарплата не може бути від'ємною")
        self._salary = value

    @property
    def days_worked(self):
        return self._days_worked

    @days_worked.setter
    def days_worked(self, value):
        if value < 0 or value > 31:
            raise ValueError("Кількість днів має бути в діапазоні 0-31")
        self._days_worked = value

    @property
    def bonus_percent(self):
        return self._bonus_percent

    @bonus_percent.setter
    def bonus_percent(self, value):
        if value < 0:
            raise ValueError("Відсоток бонусу не може бути від'ємним")
        self._bonus_percent = value

    def calculate_monthly_salary(self):
        return (self._salary / 30) * self._days_worked

    def calculate_bonus(self):
        return (self._salary / 100) * self._bonus_percent

    def __str__(self):
        return (f"Співробітник: {self._name}, "
                f"Зарплата: {self._salary} грн/міс, "
                f"Відпрацьовано днів: {self._days_worked}")
