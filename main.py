from address_book import AddressBook, Record
def input_error(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except AttributeError:
            return "Contact not found."
        except ValueError:
            return "Invalid input. Please check the entered data."
        except IndexError:
          return "Not enough arguments. Please provide all required information."
        except KeyError:
          return "Contact not found."
    return wrapper

def parse_input(user_input):
    parts = user_input.strip().split()
    command = parts[0].lower() if parts else ""
    args = parts[1:]

    return command, args

@input_error
def add_contact(args, book):
    name,phone = args
    record = book.find(name)
    if record:
        record.add_phone(phone)
    else:
        record = Record(name)
        record.add_phone(phone)
        book.add_record(record)
    return "Contact added."

@input_error
def change_contact(args, book):
    name, old_phone, new_phone = args
    record = book.find(name)
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."
    
@input_error
def get_phone(args, book):
    name = args[0]
    record = book.find(name)
    return "; ".join(phone.value for phone in record.phones)
    
@input_error
def show_all_contacts(book):
    if book.data:
        return str(book)
    else:
        return "Address book is empty."
    
@input_error
def add_birthday(args, book):
    name, birthday = args
    record = book.find(name)
    record.add_birthday(birthday)
    return "Birthday added."

@input_error
def show_birthday(args, book):
    name = args[0]
    record = book.find(name)

    if record.birthday:
        return record.birthday.value
    return "Birthday not set."

@input_error
def get_birthdays(book):
    birthdays = book.get_upcoming_birthdays()
    return "\n".join(birthdays) if birthdays else "No upcoming birthdays."


def main():
    book = AddressBook()

    print("Welcome to the Assistant bot!")

    while True:
        user_input = input("Enter command: ")
        command, args = parse_input(user_input)

        if command in ["exit", "close",]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args,book))

        elif command == "change":
            print(change_contact(args,book))

        elif command == "phone":
            print(get_phone(args,book))         

        elif command == "all":
            print(show_all_contacts(book))

        elif command == "add-birthday":
            print(add_birthday(args,book))

        elif command == "show-birthday":
            print(show_birthday(args,book))

        elif command == "birthdays":
            print(get_birthdays(book))

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
