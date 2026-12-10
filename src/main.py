
"""
UC5: Address Book Application

UC1 - Create Contact
UC2 - Add Contact
UC3 - Edit Contact
UC4 - Delete Contact
UC5 - Add Multiple Contacts
"""

from models.contact import Contact
from models.address_book import AddressBook


def main():

    print("Welcome to Address Book Program")

    address_book = AddressBook()

    while True:

        print("\n----- Address Book Menu -----")
        print("1. Add Contact")
        print("2. Edit Contact")
        print("3. Delete Contact")
        print("4. Display All Contacts")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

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

        elif choice == "2":

            print("\n----- Edit Contact -----")

            first_name = input("Enter First Name to Search: ")
            last_name = input("Enter Last Name to Search: ")

            address_book.edit_contact(first_name, last_name)

        elif choice == "3":

            print("\n----- Delete Contact -----")

            first_name = input("Enter First Name to Delete: ")
            last_name = input("Enter Last Name to Delete: ")

            address_book.delete_contact(first_name, last_name)

        elif choice == "4":

            address_book.display_contacts()

        elif choice == "5":

            print("\nExiting Address Book Program.")
            break

        else:

            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
