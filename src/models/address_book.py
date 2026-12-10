
"""
UC7: Prevent duplicate contacts in an Address Book.

Preserves:
UC2 - Add Contact
UC3 - Edit Contact
UC4 - Delete Contact
UC5 - Multiple Contacts
"""

from models.contact import Contact


class AddressBook:

    def __init__(self):
        self.contacts = []

    # UC2, UC5 and UC7: Add a contact without duplicates
    def add_contact(self, contact):

        if not isinstance(contact, Contact):
            print("\nInvalid contact object!")
            return

        # Check whether the person already exists
        if contact in self.contacts:
            print("\nDuplicate contact! Person already exists.")
            return

        self.contacts.append(contact)
        print("\nContact added successfully!")

    # UC3: Edit an existing contact by name
    def edit_contact(self, first_name, last_name):

        if not self.contacts:
            print("\nAddress Book is empty!")
            return

        for contact in self.contacts:

            if (contact.first_name.strip().lower()
                    == first_name.strip().lower()
                    and contact.last_name.strip().lower()
                    == last_name.strip().lower()):

                print("\nContact found! Enter updated details.")

                contact.address = input("Enter New Address: ")
                contact.city = input("Enter New City: ")
                contact.state = input("Enter New State: ")
                contact.zip_code = input("Enter New ZIP Code: ")
                contact.phone_number = input("Enter New Phone Number: ")
                contact.email = input("Enter New Email: ")

                print("\nContact updated successfully!")
                return

        print("\nContact not found!")

    # UC4: Delete a contact by name
    def delete_contact(self, first_name, last_name):

        if not self.contacts:
            print("\nAddress Book is empty!")
            return

        for contact in self.contacts:

            if (contact.first_name.strip().lower()
                    == first_name.strip().lower()
                    and contact.last_name.strip().lower()
                    == last_name.strip().lower()):

                self.contacts.remove(contact)
                print("\nContact deleted successfully!")
                return

        print("\nContact not found!")

    # UC5: Display all contacts
    def display_contacts(self):

        if not self.contacts:
            print("\nAddress Book is empty!")
            return

        print("\n===== All Contacts =====")

        for index, contact in enumerate(self.contacts, start=1):
            print(f"\nContact {index}")
            contact.display_contact()
