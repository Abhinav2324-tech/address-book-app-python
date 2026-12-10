
"""
Address Book Application

UC1 - Create Contact
UC2 - Add Contact
UC3 - Edit Contact
UC4 - Delete Contact
UC5 - Multiple Contacts
UC6 - Multiple Address Books
UC7 - Prevent Duplicate Contacts
"""

from models.contact import Contact
from services.address_book_service import AddressBookService
from services.contact_service import ContactService


def main():

    print("Welcome to Address Book Program")

    address_book_service = AddressBookService()
    contact_service = ContactService()

    # Initially no address book is selected
    current_address_book = None

    while True:

        print("\n===== Address Book Main Menu =====")
        print("1. Create Address Book")
        print("2. View Address Books")
        print("3. Select Address Book")
        print("4. Add Contact")
        print("5. Edit Contact")
        print("6. Delete Contact")
        print("7. Display Contacts")
        print("8. Exit")

        choice = input("Enter your choice: ")

        # UC6: Create a new address book
        if choice == "1":

            name = input("Enter Address Book Name: ")
            result = address_book_service.create_address_book(name)
            if result == "empty_name":
                print("\nAddress book name cannot be empty!")
            elif result == "duplicate":
                print("\nAddress book already exists!")
            else:
                print(f"\nAddress book '{name.strip()}' created successfully!")

        # UC6: Display all address book names
        elif choice == "2":

            display_address_books(address_book_service.list_address_books())

        # UC6: Select an address book
        elif choice == "3":

            name = input("Enter Address Book Name to Select: ")

            selected_book = address_book_service.get_address_book(name)

            if selected_book is not None:
                current_address_book = selected_book
                print(f"\nAddress book '{name}' selected!")
            else:
                print("\nAddress book not found!")

        # UC2 and UC5: Add Contact
        elif choice == "4":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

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

            result = contact_service.add_contact(current_address_book, contact)
            if result == "invalid":
                print("\nInvalid contact object!")
            elif result == "duplicate":
                print("\nDuplicate contact! Person already exists.")
            else:
                print("\nContact added successfully!")

        # UC3: Edit Contact
        elif choice == "5":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            first_name = input("Enter First Name to Edit: ")
            last_name = input("Enter Last Name to Edit: ")

            if not contact_service.list_contacts(current_address_book):
                print("\nAddress Book is empty!")
                continue

            contact = contact_service.find_contact(
                current_address_book, first_name, last_name
            )
            if contact is None:
                print("\nContact not found!")
                continue

            print("\nContact found! Enter updated details.")
            address = input("Enter New Address: ")
            city = input("Enter New City: ")
            state = input("Enter New State: ")
            zip_code = input("Enter New ZIP Code: ")
            phone_number = input("Enter New Phone Number: ")
            email = input("Enter New Email: ")

            contact_service.edit_contact(
                contact, address, city, state, zip_code, phone_number, email
            )
            print("\nContact updated successfully!")

        # UC4: Delete Contact
        elif choice == "6":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            first_name = input("Enter First Name to Delete: ")
            last_name = input("Enter Last Name to Delete: ")

            if not contact_service.list_contacts(current_address_book):
                print("\nAddress Book is empty!")
            elif contact_service.delete_contact(
                    current_address_book, first_name, last_name):
                print("\nContact deleted successfully!")
            else:
                print("\nContact not found!")

        # UC5: Display all contacts
        elif choice == "7":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            display_contacts(contact_service.list_contacts(current_address_book))

        elif choice == "8":

            print("\nExiting Address Book Program.")
            break

        else:

            print("\nInvalid choice! Please try again.")


def display_address_books(names):
    if not names:
        print("\nNo address books available!")
        return

    print("\n----- Available Address Books -----")
    for index, name in enumerate(names, start=1):
        print(f"{index}. {name}")


def display_contacts(contacts):
    if not contacts:
        print("\nAddress Book is empty!")
        return

    print("\n===== All Contacts =====")
    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        display_contact(contact)


def display_contact(contact):
    print("\n----- Contact Details -----")
    print("First Name  :", contact.first_name)
    print("Last Name   :", contact.last_name)
    print("Address     :", contact.address)
    print("City        :", contact.city)
    print("State       :", contact.state)
    print("ZIP Code    :", contact.zip_code)
    print("Phone Number:", contact.phone_number)
    print("Email       :", contact.email)


if __name__ == "__main__":
    main()
