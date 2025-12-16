from employee import Employee


class Manager(Employee):
    PREMIUM_SIZE = 500.0  # грн за кожного

    def __init__(self, name, salary, days_worked, subordinates_count, bonus_percent=0):
        super().__init__(name, salary, days_worked, bonus_percent)
        self._subordinates_count = subordinates_count

    @property
    def subordinates_count(self):
        return self._subordinates_count

    @subordinates_count.setter
    def subordinates_count(self, value):
        if value < 0:
            raise ValueError("Кількість підлеглих не може бути від'ємною")
        self._subordinates_count = value

    def calculate_bonus(self):
        base_bonus = super().calculate_bonus()
        management_bonus = self._subordinates_count * Manager.PREMIUM_SIZE

        return base_bonus + management_bonus

    def generate_report(self):
        return f"Менеджер {self._name} керує {self._subordinates_count} співробітниками."

    def __str__(self):
        return (f"Менеджер: {self._name}, "
                f"Зарплата: {self._salary} грн/міс, "
                f"Відпрацьовано днів: {self._days_worked}, "
                f"Підлеглих: {self._subordinates_count}")
