
"""
UC5: Maintain multiple contacts using a Python list.

Preserves:
UC2 - Add Contact
UC3 - Edit Contact
UC4 - Delete Contact
"""

from models.contact import Contact


class AddressBook:

    def __init__(self):
        # An empty list to store Contact objects
        self.contacts = []

    # UC2 and UC5: Add multiple contacts
    def add_contact(self, contact):

        if isinstance(contact, Contact):
            self.contacts.append(contact)
            print("\nContact added successfully!")
        else:
            print("\nInvalid contact object!")

    # UC3: Edit an existing contact by name
    def edit_contact(self, first_name, last_name):

        if not self.contacts:
            print("\nAddress Book is empty!")
            return

        # Search through all stored contacts
        for contact in self.contacts:

            if (contact.first_name.lower() == first_name.lower()
                    and contact.last_name.lower() == last_name.lower()):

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

    # UC4: Delete an existing contact by name
    def delete_contact(self, first_name, last_name):

        if not self.contacts:
            print("\nAddress Book is empty!")
            return

        # Search for the matching contact
        for contact in self.contacts:

            if (contact.first_name.lower() == first_name.lower()
                    and contact.last_name.lower() == last_name.lower()):

                self.contacts.remove(contact)

                print("\nContact deleted successfully!")
                return

        print("\nContact not found!")

    # Display all contacts
    def display_contacts(self):

        if not self.contacts:
            print("\nAddress Book is empty!")
            return

        print("\n===== All Contacts =====")

        for index, contact in enumerate(self.contacts, start=1):
            print(f"\nContact {index}")
            contact.display_contact()
