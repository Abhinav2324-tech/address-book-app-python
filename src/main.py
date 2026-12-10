
"""
UC2: Add a New Contact Using Console Input.
"""

from models.contact import Contact
from models.address_book import AddressBook


def main():

    print("Welcome to Address Book Program")

    # Create an AddressBook object
    address_book = AddressBook()

    print("\nEnter Contact Details")

    # Accept details from the user
    first_name = input("Enter First Name: ")
    last_name = input("Enter Last Name: ")
    address = input("Enter Address: ")
    city = input("Enter City: ")
    state = input("Enter State: ")
    zip_code = input("Enter ZIP Code: ")
    phone_number = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    # Create a Contact object
    contact = Contact(
        first_name,
        last_name,
        address,
        city,
        state,
        zip_code,
        phone_number,
        email
    )

    # Add contact to Address Book
    address_book.add_contact(contact)

    # Display saved contact
    address_book.display_contacts()


if __name__ == "__main__":
    main()
