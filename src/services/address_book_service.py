
"""
Address Book Service

UC6 - Manage Multiple Address Books
UC8 - Search Contacts by City or State
UC9 - View Persons by City or State
UC10 - Count Contacts by City or State
"""

from models.address_book import AddressBook


class AddressBookService:

    def __init__(self):
        self.address_books = {}

    # UC6: Create Address Book
    def create_address_book(self, name):

        name = name.strip()

        if not name:
            return "empty_name"

        if self.get_address_book(name) is not None:
            return "duplicate"

        self.address_books[name] = AddressBook()
        return "created"

    # UC6: Get Address Book by name
    def get_address_book(self, name):

        name = name.strip().lower()

        for existing_name, address_book in self.address_books.items():

            if existing_name.lower() == name:
                return address_book

        return None

    # UC6: List all Address Books
    def list_address_books(self):
        return list(self.address_books)

    # UC8: Search Contacts by City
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

    # UC8: Search Contacts by State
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

    # UC9: Dictionary of City and Persons
    def get_city_person_dictionary(self):

        city_person_dictionary = {}

        for book_name, address_book in self.address_books.items():

            for contact in address_book.contacts:

                city = contact.city.strip().lower()

                if city not in city_person_dictionary:
                    city_person_dictionary[city] = []

                city_person_dictionary[city].append(
                    (book_name, contact)
                )

        return city_person_dictionary

    # UC9: Dictionary of State and Persons
    def get_state_person_dictionary(self):

        state_person_dictionary = {}

        for book_name, address_book in self.address_books.items():

            for contact in address_book.contacts:

                state = contact.state.strip().lower()

                if state not in state_person_dictionary:
                    state_person_dictionary[state] = []

                state_person_dictionary[state].append(
                    (book_name, contact)
                )

        return state_person_dictionary

    # UC10: Count Contacts by City
    def count_by_city(self, city):

        city_person_dictionary = self.get_city_person_dictionary()

        city = city.strip().lower()

        matching_contacts = city_person_dictionary.get(city, [])

        return len(matching_contacts)

    # UC10: Count Contacts by State
    def count_by_state(self, state):

        state_person_dictionary = self.get_state_person_dictionary()

        state = state.strip().lower()

        matching_contacts = state_person_dictionary.get(state, [])

        return len(matching_contacts)
