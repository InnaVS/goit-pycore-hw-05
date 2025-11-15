"""
Task 4: Console Bot Assistant with Error Handling
"""

from typing import Dict, Callable, List


def input_error(func: Callable) -> Callable:
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter the argument for the command"

    return inner


@input_error
def add_contact(args: List[str], contacts: Dict[str, str]) -> str:
    if len(args) < 2:
        raise ValueError("Missing arguments")

    name, phone = args[0], args[1]
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: List[str], contacts: Dict[str, str]) -> str:
    if len(args) < 2:
        raise ValueError("Missing arguments")

    name, phone = args[0], args[1]

    # Check if contact exists
    if name not in contacts:
        raise KeyError(f"Contact '{name}' not found")

    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args: List[str], contacts: Dict[str, str]) -> str:
    if len(args) < 1:
        raise IndexError("Name argument missing")

    name = args[0]

    # This will raise KeyError if contact doesn't exist
    phone = contacts[name]
    return f"{name}: {phone}"


@input_error
def show_all(args: List[str], contacts: Dict[str, str]) -> str:
    if not contacts:
        return "No contacts saved."

    # Build a formatted string with all contacts
    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")

    return "\n".join(result)


def parse_input(user_input: str) -> tuple:
    parts = user_input.strip().split()

    if not parts:
        return "", []

    command = parts[0].lower()
    args = parts[1:]

    return command, args


def main():
    # Dictionary to store contacts
    contacts = {}

    # Welcome message
    print("Welcome to the assistant bot!")

    # Main loop
    while True:
        # Get user input
        user_input = input("Enter a command: ").strip()

        # Parse the input
        command, args = parse_input(user_input)

        # Handle commands
        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            result = add_contact(args, contacts)
            print(result)

        elif command == "change":
            result = change_contact(args, contacts)
            print(result)

        elif command == "phone":
            result = show_phone(args, contacts)
            print(result)

        elif command == "all":
            result = show_all(args, contacts)
            print(result)

        elif command == "":
            # Empty input, just continue
            continue

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
