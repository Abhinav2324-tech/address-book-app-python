
"""
UC3: Edit an existing contact by name.
"""

from models.contact import Contact
from models.address_book import AddressBook


def main():

    print("Welcome to Address Book Program")

    # Create Address Book object
    address_book = AddressBook()

    # UC2: Add a contact
    print("\nEnter Contact Details")

    first_name = input("Enter First Name: ")
    last_name = input("Enter Last Name: ")
    address = input("Enter Address: ")
    city = input("Enter City: ")
    state = input("Enter State: ")
    zip_code = input("Enter ZIP Code: ")
    phone_number = input("Enter Phone Number: ")
    email = input("Enter Email: ")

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

    address_book.add_contact(contact)

    print("\n----- Original Contact -----")
    address_book.display_contacts()

    # UC3: Edit a contact
    print("\n----- Edit Contact -----")

    search_first_name = input("Enter First Name to Search: ")
    search_last_name = input("Enter Last Name to Search: ")

    address_book.edit_contact(
        search_first_name,
        search_last_name
    )

    # Display contact after editing
    print("\n----- Contact After Editing -----")
    address_book.display_contacts()


if __name__ == "__main__":
    main()
