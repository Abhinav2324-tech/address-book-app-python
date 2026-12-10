
"""
UC2: Add a new contact to the Address Book.
"""

from models.contact import Contact


class AddressBook:

    def __init__(self):
        self.contact = None

    def add_contact(self, contact):
        if isinstance(contact, Contact):
            self.contact = contact
            print("\nContact added successfully!")
        else:
            print("Invalid contact object!")

    def display_contacts(self):
        if self.contact is None:
            print("\nAddress Book is empty!")
        else:
            self.contact.display_contact()
