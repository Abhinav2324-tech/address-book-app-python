
"""
UC6: Manage multiple address books using a Python dictionary.
"""

from models.address_book import AddressBook


class AddressBookService:

    def __init__(self):
        # Dictionary: address book name -> AddressBook object
        self.address_books = {}

    # UC6: Create a new address book
    def create_address_book(self, name):

        name = name.strip()

        # Check for an empty name
        if not name:
            print("\nAddress book name cannot be empty!")
            return

        # Ensure address book names are unique
        for existing_name in self.address_books:

            if existing_name.lower() == name.lower():
                print("\nAddress book already exists!")
                return

        # Store a new AddressBook object in the dictionary
        self.address_books[name] = AddressBook()

        print(f"\nAddress book '{name}' created successfully!")

    # UC6: Retrieve an address book by name
    def get_address_book(self, name):

        for existing_name in self.address_books:

            if existing_name.lower() == name.strip().lower():
                return self.address_books[existing_name]

        print("\nAddress book not found!")
        return None

    # Display available address book names
    def display_address_books(self):

        if not self.address_books:
            print("\nNo address books available!")
            return

        print("\n----- Available Address Books -----")

        for index, name in enumerate(self.address_books, start=1):
            print(f"{index}. {name}")
