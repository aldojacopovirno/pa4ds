# Assignment
# Create a program that manages a list of contacts. A Contact class has a name, a
# phone number, and an email, and a method that displays them. Store the contacts
# in a dictionary, where the key is the name of the contact. Show a menu that lets
# the user add a contact, display all the contacts, search for a contact by name,
# save the contacts to a text file, and load them from that file. Choose a text
# format for the file, and display the result at the end of each operation.
#
# Solution

from pathlib import Path

FILENAME = Path(__file__).parent / 'contacts.txt'

# Each line of the file is a contact, e.g. Ada;555-0100;ada@example.com
SEPARATOR = ';'


class Contact:
    def __init__(self, name: str, phone_number: str, email: str):
        self.name = name
        self.phone_number = phone_number
        self.email = email

    def __repr__(self) -> str:
        return f"Contact({self.name!r}, {self.phone_number!r}, {self.email!r})"

    def information(self) -> None:
        """Display the contact."""
        print(f"Name: {self.name}, Phone: {self.phone_number}, Email: {self.email}")


def read_field(prompt: str) -> str:
    """Ask for a value until it is not empty and can be saved to the file."""
    while True:
        value = input(prompt).strip()

        if value == '':
            print("This field cannot be empty.")
        # A separator inside a value would split it in two when loading the file.
        elif SEPARATOR in value:
            print(f"The character '{SEPARATOR}' is not allowed.")
        else:
            return value


def add_contact(contacts: dict[str, Contact]) -> None:
    """Ask for the details of a contact and add it to the dictionary."""
    name = read_field("Name: ")
    phone_number = read_field("Phone number: ")
    email = read_field("Email: ")

    # Keys are unique, so a second contact with the same name replaces the first.
    if name in contacts:
        print(f"{name} already exists: the contact will be updated.")

    contacts[name] = Contact(name, phone_number, email)
    print("Contact saved in the list:")
    contacts[name].information()


def display_contacts(contacts: dict[str, Contact]) -> None:
    """Display all the contacts."""
    if len(contacts) == 0:
        print("The contact list is empty.")
        return

    for contact in contacts.values():
        contact.information()


def search_contact(contacts: dict[str, Contact]) -> None:
    """Ask for a name and display the contact with that name, if any."""
    name = read_field("Name to search: ")

    # The name is the key, so the contact is found without a loop.
    if name in contacts:
        print("Contact found:")
        contacts[name].information()
    else:
        print(f"No contact found with the name {name}.")


def save_contacts(contacts: dict[str, Contact], filename: Path) -> None:
    """Write the contacts to the file, one per line."""
    try:
        # 'w' replaces the old content: contacts that were in the file but have
        # not been loaded are lost.
        with open(filename, 'w', encoding='utf-8') as file:
            for contact in contacts.values():
                fields = [contact.name, contact.phone_number, contact.email]
                file.write(SEPARATOR.join(fields) + '\n')
    except OSError as error:
        print(f"Error: the file cannot be saved ({error}).")
    else:
        print(f"{len(contacts)} contact(s) saved to {filename.name}.")


def load_contacts(contacts: dict[str, Contact], filename: Path) -> None:
    """Add the contacts in the file to the dictionary, and display them all."""
    loaded = 0

    try:
        with open(filename, encoding='utf-8') as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if line == '':
                    continue

                fields = line.split(SEPARATOR)
                if len(fields) != 3:
                    print(f"Line {line_number} skipped: it must have three fields.")
                    continue

                # A contact already in the dictionary is replaced by the one with
                # the same name in the file.
                name, phone_number, email = fields
                contacts[name] = Contact(name, phone_number, email)
                loaded += 1
    except FileNotFoundError:
        print(f"Error: the file {filename.name} does not exist.")
    # else runs only if the file was read without errors.
    else:
        print(f"{loaded} contact(s) loaded from {filename.name}.")
        display_contacts(contacts)


def main() -> None:
    """Show the menu and run the chosen operation until the user exits."""
    contacts: dict[str, Contact] = {}

    while True:
        print("\n1. Add a contact")
        print("2. Display the contacts")
        print("3. Search for a contact")
        print("4. Save the contacts to a file")
        print("5. Load the contacts from a file")
        print("6. Exit")

        # The choice is only compared, so it can stay a string.
        choice = input("Choose an option: ").strip()

        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            display_contacts(contacts)
        elif choice == '3':
            search_contact(contacts)
        elif choice == '4':
            save_contacts(contacts, FILENAME)
        elif choice == '5':
            load_contacts(contacts, FILENAME)
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
