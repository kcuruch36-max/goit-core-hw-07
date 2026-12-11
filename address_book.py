from collections import UserDict
from datetime import datetime, timedelta

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass

class Phone(Field):
    def __init__(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)

class Birthday(Field):
    def __init__(self, value):
        try:
            datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Invalid date format. Please use DD.MM.YYYY.")
        super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)

    def remove_phone(self, phone):
        found_phone = self.find_phone(phone)

        if found_phone:
            self.phones.remove(found_phone)
        else:
            raise ValueError("Phone number not found.")

    def edit_phone(self, old_phone, new_phone):
        found_phone = self.find_phone(old_phone)

        if not found_phone:
            raise ValueError("Phone number not found.")

        new_phone = Phone(new_phone)
        index = self.phones.index(found_phone)
        self.phones[index] = new_phone

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p
        return None
    
    def __str__(self):
        birthday = self.birthday.value if self.birthday else "Not specified"
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}, birthday: {birthday}"

class AddressBook(UserDict):


    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)
    
    def delete(self, name):
        if name in self.data:
            del self.data[name]

    def get_upcoming_birthdays(self):
        today = datetime.now().date()
        upcoming_birthdays = []

        for record in self.data.values():
           if record.birthday:
               birthday = datetime.strptime(
                record.birthday.value, "%d.%m.%Y"
            ).date()

               birthday = birthday.replace(year=today.year)

               if birthday < today:
                birthday = birthday.replace(year=today.year + 1)

            # перенесення дати на понеділок, якщо вона випадає на вихідні
               if birthday.weekday() == 5:  # Saturday
                birthday += timedelta(days=2)
               elif birthday.weekday() == 6:  # Sunday
                birthday += timedelta(days=1)

               days_until_birthday = (birthday - today).days

               if 0 <= days_until_birthday <= 7:
                upcoming_birthdays.append(
                    f"{record.name.value}: {birthday.strftime('%d.%m.%Y')}"
                )

        return upcoming_birthdays

    def __str__(self):
        return "\n".join(str(record) for record in self.data.values())


# Створення нової адресної книги
book = AddressBook()
print(book.get_upcoming_birthdays())
