
"""
Address Book Application
START + UC1: Welcome message and contact creation.
"""

from models.contact import Contact


def main():
    print("Welcome to Address Book Program")

    contact = Contact(
        "Rahul",
        "Sharma",
        "MG Road",
        "Bangalore",
        "Karnataka",
        "560001",
        "9876543210",
        "rahul@example.com"
    )

    contact.display_contact()


if __name__ == "__main__":
    main()
