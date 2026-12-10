
"""
UC6: Address Book Application

UC1 - Create Contact
UC2 - Add Contact
UC3 - Edit Contact
UC4 - Delete Contact
UC5 - Multiple Contacts
UC6 - Multiple Address Books
"""

from models.contact import Contact
from services.address_book_service import AddressBookService


def main():

    print("Welcome to Address Book Program")

    service = AddressBookService()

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
            service.create_address_book(name)

        # UC6: Display all address book names
        elif choice == "2":

            service.display_address_books()

        # UC6: Select an address book
        elif choice == "3":

            name = input("Enter Address Book Name to Select: ")

            selected_book = service.get_address_book(name)

            if selected_book is not None:
                current_address_book = selected_book
                print(f"\nAddress book '{name}' selected!")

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

            current_address_book.add_contact(contact)

        # UC3: Edit Contact
        elif choice == "5":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            first_name = input("Enter First Name to Edit: ")
            last_name = input("Enter Last Name to Edit: ")

            current_address_book.edit_contact(first_name, last_name)

        # UC4: Delete Contact
        elif choice == "6":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            first_name = input("Enter First Name to Delete: ")
            last_name = input("Enter Last Name to Delete: ")

            current_address_book.delete_contact(first_name, last_name)

        # UC5: Display all contacts
        elif choice == "7":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            current_address_book.display_contacts()

        elif choice == "8":

            print("\nExiting Address Book Program.")
            break

        else:

            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
