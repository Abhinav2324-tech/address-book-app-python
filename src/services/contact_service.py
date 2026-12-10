"""Manage contacts in the selected address book."""

from models.contact import Contact


class ContactService:

    def add_contact(self, address_book, contact):
        if not isinstance(contact, Contact):
            return "invalid"

        if contact in address_book.contacts:
            return "duplicate"

        address_book.contacts.append(contact)
        return "added"

    def find_contact(self, address_book, first_name, last_name):
        first_name = first_name.strip().lower()
        last_name = last_name.strip().lower()

        for contact in address_book.contacts:
            if (contact.first_name.strip().lower() == first_name
                    and contact.last_name.strip().lower() == last_name):
                return contact

        return None

    def edit_contact(self, contact, address, city, state, zip_code,
                     phone_number, email):
        contact.address = address
        contact.city = city
        contact.state = state
        contact.zip_code = zip_code
        contact.phone_number = phone_number
        contact.email = email

    def delete_contact(self, address_book, first_name, last_name):
        contact = self.find_contact(address_book, first_name, last_name)
        if contact is None:
            return False

        address_book.contacts.remove(contact)
        return True

    def list_contacts(self, address_book):
        return address_book.contacts[:]
