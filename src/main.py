
"""
Address Book Application

UC1  - Create Contact
UC2  - Add Contact
UC3  - Edit Contact
UC4  - Delete Contact
UC5  - Multiple Contacts
UC6  - Multiple Address Books
UC7  - Prevent Duplicate Contacts
UC8  - Search Contacts by City or State
UC9  - View Persons by City or State
UC10 - Count Contacts by City or State
UC11 - Sort Contacts by Name
UC12 - Sort Contacts by City, State or ZIP
"""

from models.contact import Contact
from services.address_book_service import AddressBookService
from services.contact_service import ContactService


def main():

    print("Welcome to Address Book Program")

    address_book_service = AddressBookService()
    contact_service = ContactService()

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
        print("8. Search Contacts by City")
        print("9. Search Contacts by State")
        print("10. View Persons by City")
        print("11. View Persons by State")
        print("12. Count Contacts by City")
        print("13. Count Contacts by State")
        print("14. Sort Contacts by Name")
        print("15. Sort Contacts by City")
        print("16. Sort Contacts by State")
        print("17. Sort Contacts by ZIP")
        print("18. Exit")

        choice = input("Enter your choice: ")

        # UC6: Create Address Book
        if choice == "1":

            name = input("Enter Address Book Name: ")

            result = address_book_service.create_address_book(name)

            if result == "empty_name":
                print("\nAddress book name cannot be empty!")
            elif result == "duplicate":
                print("\nAddress book already exists!")
            else:
                print(
                    f"\nAddress book '{name.strip()}' created successfully!"
                )

        # UC6: View Address Books
        elif choice == "2":

            display_address_books(
                address_book_service.list_address_books()
            )

        # UC6: Select Address Book
        elif choice == "3":

            name = input("Enter Address Book Name to Select: ")

            selected_book = address_book_service.get_address_book(name)

            if selected_book is not None:
                current_address_book = selected_book
                print(f"\nAddress book '{name}' selected!")
            else:
                print("\nAddress book not found!")

        # UC2, UC5, UC7: Add Contact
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

            result = contact_service.add_contact(
                current_address_book, contact
            )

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
                contact,
                address,
                city,
                state,
                zip_code,
                phone_number,
                email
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

        # UC5: Display Contacts
        elif choice == "7":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            display_contacts(
                contact_service.list_contacts(current_address_book)
            )

        # UC8: Search by City
        elif choice == "8":

            city = input("Enter City to Search: ")

            results = address_book_service.search_by_city(city)

            display_search_results(results)

        # UC8: Search by State
        elif choice == "9":

            state = input("Enter State to Search: ")

            results = address_book_service.search_by_state(state)

            display_search_results(results)

        # UC9: View Persons by City
        elif choice == "10":

            city = input("Enter City to View: ")

            city_dictionary = (
                address_book_service.get_city_person_dictionary()
            )

            results = city_dictionary.get(
                city.strip().lower(), []
            )

            display_search_results(results)

        # UC9: View Persons by State
        elif choice == "11":

            state = input("Enter State to View: ")

            state_dictionary = (
                address_book_service.get_state_person_dictionary()
            )

            results = state_dictionary.get(
                state.strip().lower(), []
            )

            display_search_results(results)

        # UC10: Count Contacts by City
        elif choice == "12":

            city = input("Enter City to Count: ")

            count = address_book_service.count_by_city(city)

            print(f"\nNumber of contacts in {city.strip()}: {count}")

        # UC10: Count Contacts by State
        elif choice == "13":

            state = input("Enter State to Count: ")

            count = address_book_service.count_by_state(state)

            print(f"\nNumber of contacts in {state.strip()}: {count}")

        # UC11: Sort Contacts by Name
        elif choice == "14":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            sorted_contacts = contact_service.sort_contacts_by_name(
                current_address_book
            )

            print("\n----- Contacts Sorted by Name -----")
            display_contacts(sorted_contacts)

        # UC12: Sort Contacts by City
        elif choice == "15":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            sorted_contacts = contact_service.sort_contacts_by_city(
                current_address_book
            )

            print("\n----- Contacts Sorted by City -----")
            display_contacts(sorted_contacts)

        # UC12: Sort Contacts by State
        elif choice == "16":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            sorted_contacts = contact_service.sort_contacts_by_state(
                current_address_book
            )

            print("\n----- Contacts Sorted by State -----")
            display_contacts(sorted_contacts)

        # UC12: Sort Contacts by ZIP
        elif choice == "17":

            if current_address_book is None:
                print("\nPlease select an address book first!")
                continue

            sorted_contacts = contact_service.sort_contacts_by_zip(
                current_address_book
            )

            print("\n----- Contacts Sorted by ZIP -----")
            display_contacts(sorted_contacts)

        # Exit
        elif choice == "18":

            print("\nExiting Address Book Program.")
            break

        else:
            print("\nInvalid choice! Please try again.")


# Display available Address Books
def display_address_books(names):

    if not names:
        print("\nNo address books available!")
        return

    print("\n----- Available Address Books -----")

    for index, name in enumerate(names, start=1):
        print(f"{index}. {name}")


# Display Contacts from selected Address Book
def display_contacts(contacts):

    if not contacts:
        print("\nAddress Book is empty!")
        return

    print("\n===== All Contacts =====")

    for index, contact in enumerate(contacts, start=1):

        print(f"\nContact {index}")
        display_contact(contact)


# Display search and view results
def display_search_results(results):

    if not results:
        print("\nNo matching contacts found!")
        return

    print("\n===== Search Results =====")

    for index, (book_name, contact) in enumerate(
            results, start=1):

        print(f"\nResult {index}")
        print("Address Book:", book_name)

        display_contact(contact)

    print(f"\nTotal matching contacts: {len(results)}")


# Display Contact using the UC11 __str__() method
def display_contact(contact):

    print(contact)


if __name__ == "__main__":
    main()
