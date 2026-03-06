from collections import UserDict


class Field:
    """Базовий клас для полів запису"""
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Клас для зберігання імені контакту. Обов'язкове поле"""
    def __init__(self, value):
        if not value:
            raise ValueError("Ім'я не може бути порожнім")
        super().__init__(value)


class Phone(Field):
    """Клас для зберігання номера телефону. Валідація: 10 цифр"""
    def __init__(self, value):
        if not (len(value) == 10 and value.isdigit()):
            raise ValueError("Неправильний формат телефону")
        super().__init__(value)


class Record:
    """Клас для зберігання інформації про контакт"""
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        """Додає телефон до списку"""
        phone_obj = Phone(phone)
        self.phones.append(phone_obj)

    def remove_phone(self, phone):
        """Видаляє телефон зі списку"""
        for found_phone in self.phones:
            if found_phone.value == phone:
                self.phones.remove(found_phone)
                break

    def edit_phone(self, old_phone, new_phone):
        """Редагує телефон (видаляє старий, додає новий)"""
        self.remove_phone(old_phone)
        self.add_phone(new_phone)

    def find_phone(self, phone):
        """Знаходить телефон у списку. Повертає об'єкт Phone або None"""
        for found_phone_obj in self.phones:
            if found_phone_obj.value == phone:
                return found_phone_obj
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    """Клас для зберігання та управління записами"""
    def add_record(self, record):
        """Додає запис до адресної книги"""
        self.data[record.name.value] = record

    def find(self, name):
        """Знаходить запис за ім'ям. Повертає Record або None"""
        return self.data.get(name)

    def delete(self, name):
        """Видаляє запис за ім'ям"""
        if name in self.data:
            del self.data[name]