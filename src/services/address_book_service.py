"""UC6: Manage multiple address books using a Python dictionary."""

from models.address_book import AddressBook


class AddressBookService:

    def __init__(self):
        self.address_books = {}

    def create_address_book(self, name):
        name = name.strip()
        if not name:
            return "empty_name"

        if self.get_address_book(name) is not None:
            return "duplicate"

        self.address_books[name] = AddressBook()
        return "created"

    def get_address_book(self, name):
        name = name.strip().lower()
        for existing_name, address_book in self.address_books.items():
            if existing_name.lower() == name:
                return address_book

        return None

    def list_address_books(self):
        return list(self.address_books)
