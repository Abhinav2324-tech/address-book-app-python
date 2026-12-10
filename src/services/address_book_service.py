
"""
Manage multiple address books using a dictionary.

UC6 - Multiple Address Books
UC8 - Search Contacts by City or State
"""

from models.address_book import AddressBook


class AddressBookService:

    def __init__(self):
        self.address_books = {}

    # UC6: Create an address book
    def create_address_book(self, name):

        name = name.strip()

        if not name:
            return "empty_name"

        if self.get_address_book(name) is not None:
            return "duplicate"

        self.address_books[name] = AddressBook()
        return "created"

    # UC6: Get address book by name
    def get_address_book(self, name):

        name = name.strip().lower()

        for existing_name, address_book in self.address_books.items():

            if existing_name.lower() == name:
                return address_book

        return None

    # UC6: List all address books
    def list_address_books(self):
        return list(self.address_books)

    # UC8: Search contacts by city
    def search_by_city(self, city):

        matching_contacts = []
        city = city.strip().lower()

        for book_name, address_book in self.address_books.items():

            for contact in address_book.contacts:

                if contact.city.strip().lower() == city:
                    matching_contacts.append(
                        (book_name, contact)
                    )

        return matching_contacts

    # UC8: Search contacts by state
    def search_by_state(self, state):

        matching_contacts = []
        state = state.strip().lower()

        for book_name, address_book in self.address_books.items():

            for contact in address_book.contacts:

                if contact.state.strip().lower() == state:
                    matching_contacts.append(
                        (book_name, contact)
                    )

        return matching_contacts
