
"""
Contact Service

UC2  - Add Contact
UC3  - Edit Contact
UC4  - Delete Contact
UC5  - Multiple Contacts
UC7  - Prevent Duplicate Contacts
UC11 - Sort Contacts by Name
UC12 - Sort Contacts by City, State or ZIP
"""

from models.contact import Contact


class ContactService:

    # UC2, UC5, UC7: Add Contact
    def add_contact(self, address_book, contact):

        if not isinstance(contact, Contact):
            return "invalid"

        if contact in address_book.contacts:
            return "duplicate"

        address_book.contacts.append(contact)
        return "added"

    # UC3: Find Contact by Name
    def find_contact(self, address_book, first_name, last_name):

        first_name = first_name.strip().lower()
        last_name = last_name.strip().lower()

        for contact in address_book.contacts:

            if (contact.first_name.strip().lower() == first_name
                    and contact.last_name.strip().lower() == last_name):

                return contact

        return None

    # UC3: Edit Contact
    def edit_contact(self, contact, address, city, state, zip_code,
                     phone_number, email):

        contact.address = address
        contact.city = city
        contact.state = state
        contact.zip_code = zip_code
        contact.phone_number = phone_number
        contact.email = email

    # UC4: Delete Contact
    def delete_contact(self, address_book, first_name, last_name):

        contact = self.find_contact(
            address_book, first_name, last_name
        )

        if contact is None:
            return False

        address_book.contacts.remove(contact)
        return True

    # UC5: Return Contacts
    def list_contacts(self, address_book):

        return address_book.contacts[:]

    # UC11: Sort Contacts by Name
    def sort_contacts_by_name(self, address_book):

        return sorted(
            address_book.contacts,
            key=lambda contact: (
                contact.first_name.strip().lower(),
                contact.last_name.strip().lower()
            )
        )

    # UC12: Sort Contacts by City
    def sort_contacts_by_city(self, address_book):

        return sorted(
            address_book.contacts,
            key=lambda contact: contact.city.strip().lower()
        )

    # UC12: Sort Contacts by State
    def sort_contacts_by_state(self, address_book):

        return sorted(
            address_book.contacts,
            key=lambda contact: contact.state.strip().lower()
        )

    # UC12: Sort Contacts by ZIP Code
    def sort_contacts_by_zip(self, address_book):

        return sorted(
            address_book.contacts,
            key=lambda contact: contact.zip_code.strip()
        )
