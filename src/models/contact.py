
"""
Contact Entity

UC1 - Store Contact Details
UC7 - Compare Contacts using __eq__()
UC11 - Represent Contact using __str__()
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

    # UC7: Compare contacts by name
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

    # UC11: String representation of a contact
    def __str__(self):

        return (
            "\n----- Contact Details -----"
            f"\nFirst Name  : {self.first_name}"
            f"\nLast Name   : {self.last_name}"
            f"\nAddress     : {self.address}"
            f"\nCity        : {self.city}"
            f"\nState       : {self.state}"
            f"\nZIP Code    : {self.zip_code}"
            f"\nPhone Number: {self.phone_number}"
            f"\nEmail       : {self.email}"
        )
