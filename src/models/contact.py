
"""
UC7: Prevent duplicate contacts using __eq__().

Two contacts are considered equal if their
first name and last name are the same.
"""


class Contact:

    def __init__(self, first_name, last_name, address,
                 city, state, zip_code, phone_number, email):

        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.phone_number = phone_number
        self.email = email

    # UC7: Override equality comparison
    def __eq__(self, other):

        if not isinstance(other, Contact):
            return NotImplemented

        return (
            self.first_name.strip().lower()
            == other.first_name.strip().lower()
            and
            self.last_name.strip().lower()
            == other.last_name.strip().lower()
        )

    def display_contact(self):
        print("\n----- Contact Details -----")
        print("First Name  :", self.first_name)
        print("Last Name   :", self.last_name)
        print("Address     :", self.address)
        print("City        :", self.city)
        print("State       :", self.state)
        print("ZIP Code    :", self.zip_code)
        print("Phone Number:", self.phone_number)
        print("Email       :", self.email)
