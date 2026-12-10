
"""
UC4: Delete an existing contact using the person's name.
"""

from models.contact import Contact


class AddressBook:

    def __init__(self):
        self.contact = None

    # UC2: Add a contact
    def add_contact(self, contact):

        if isinstance(contact, Contact):
            self.contact = contact
            print("\nContact added successfully!")
        else:
            print("\nInvalid contact object!")

    # UC3: Edit an existing contact by name
    def edit_contact(self, first_name, last_name):

        if self.contact is None:
            print("\nAddress Book is empty!")
            return

        if (self.contact.first_name.lower() == first_name.lower()
                and self.contact.last_name.lower() == last_name.lower()):

            print("\nContact found! Enter updated details.")

            self.contact.address = input("Enter New Address: ")
            self.contact.city = input("Enter New City: ")
            self.contact.state = input("Enter New State: ")
            self.contact.zip_code = input("Enter New ZIP Code: ")
            self.contact.phone_number = input("Enter New Phone Number: ")
            self.contact.email = input("Enter New Email: ")

            print("\nContact updated successfully!")

        else:
            print("\nContact not found!")

    # UC4: Delete an existing contact by name
    def delete_contact(self, first_name, last_name):

        if self.contact is None:
            print("\nAddress Book is empty!")
            return

        if (self.contact.first_name.lower() == first_name.lower()
                and self.contact.last_name.lower() == last_name.lower()):

            self.contact = None
            print("\nContact deleted successfully!")

        else:
            print("\nContact not found!")

    # Display the stored contact
    def display_contacts(self):

        if self.contact is None:
            print("\nAddress Book is empty!")
        else:
            self.contact.display_contact()
