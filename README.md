# Address Book Management System — Core Python

A console-based Address Book Management System developed using **Core Python**. The application allows users to create and manage multiple address books, maintain contact information, prevent duplicate entries, search and view contacts by location, count contacts, and sort contacts by different attributes.

This project implements **UC1–UC12** from the BridgeLabz Address Book System requirements.

## Technologies Used

- **Language:** Python 3
- **Concepts:** Object-Oriented Programming (OOP), Classes and Objects, Lists, Dictionaries, Tuples, Loops, Conditional Statements, Functions, and Magic Methods
- **Version Control:** Git and GitHub
- **Interface:** Command-Line Interface (CLI)

No external libraries, frameworks, or databases are required.

## Project Structure

```text
address-book-app-python/
│
├── src/
│   ├── main.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── contact.py
│   │   └── address_book.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── contact_service.py
│   │   └── address_book_service.py
│   │
│   ├── exceptions/
│   ├── utils/
│   └── file_io/
│
├── .gitignore
└── README.md
```

## Architecture

The application follows a layered architecture to separate data representation, business logic, and user interaction.

| Layer | Responsibility |
|---|---|
| **Models** | Defines `Contact` and `AddressBook` entities and their attributes |
| **Services** | Handles contact management, duplicate prevention, searching, grouping, counting, and sorting |
| **Main** | Manages console input, menu navigation, and output display |

**Application Flow:**

```text
User (Console)
      |
      v
   main.py
      |
      v
Service Layer
      |
      v
 Model Layer
```

### Main Components

**Contact (`models/contact.py`)**
- Stores a person's first name, last name, address, city, state, ZIP code, phone number, and email.
- Implements `__eq__()` to compare contacts by name.
- Implements `__str__()` to display contact details.

**AddressBook (`models/address_book.py`)**
- Maintains a list of `Contact` objects.

**ContactService (`services/contact_service.py`)**
- Adds, finds, edits, and deletes contacts.
- Prevents duplicate entries.
- Sorts contacts by name, city, state, or ZIP code.

**AddressBookService (`services/address_book_service.py`)**
- Manages multiple uniquely named address books using a dictionary.
- Searches contacts across address books.
- Groups and counts contacts by city or state.

## Implemented Use Cases

| Use Case | Description |
|---|---|
| UC1 | Create a Contact with personal information |
| UC2 | Add a Contact using console input |
| UC3 | Edit an existing Contact by name |
| UC4 | Delete an existing Contact by name |
| UC5 | Maintain multiple Contacts using a Python list |
| UC6 | Manage multiple uniquely named Address Books using a dictionary |
| UC7 | Prevent duplicate Contacts within an Address Book |
| UC8 | Search Contacts by city or state across multiple Address Books |
| UC9 | View Persons by city or state using dictionaries |
| UC10 | Count Contacts by city or state |
| UC11 | Sort Contacts alphabetically by name |
| UC12 | Sort Contacts by city, state, or ZIP code |

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/Abhinav2324-tech/address-book-app-python.git
```

### 2. Navigate to the Project

```bash
cd address-book-app-python
```

### 3. Run the Application

```bash
python src/main.py
```

Ensure Python 3 is installed.

## Application Menu

```text
Welcome to Address Book Program

===== Address Book Main Menu =====
1. Create Address Book
2. View Address Books
3. Select Address Book
4. Add Contact
5. Edit Contact
6. Delete Contact
7. Display Contacts
8. Search Contacts by City
9. Search Contacts by State
10. View Persons by City
11. View Persons by State
12. Count Contacts by City
13. Count Contacts by State
14. Sort Contacts by Name
15. Sort Contacts by City
16. Sort Contacts by State
17. Sort Contacts by ZIP
18. Exit
```

### Example Usage

1. Create an address book named `Family`.
2. Select the `Family` address book.
3. Add contacts such as Rahul Sharma and Priya Patel.
4. Edit, delete, or display contacts.
5. Search and view persons belonging to a particular city or state.
6. Count the contacts for a city or state.
7. Sort contacts alphabetically or by city, state, or ZIP.

## Key Features

- Menu-driven console application
- Multiple address books with unique names
- Multiple contacts within each address book
- Case-insensitive duplicate prevention based on first and last name
- Contact searching and grouping by city or state
- Contact counting by location
- Sorting without modifying the original insertion order
- Separation of entities, business logic, and console operations

## Data Storage

The application currently stores address books and contacts **in memory using Python lists and dictionaries**.

Data is available while the program is running and is not persisted after the application exits.

## Git Workflow

The project follows a feature-branch development workflow.

```text
main
 |
 ├── feature/UC1/create-contact
 ├── feature/UC2/add-contact
 ├── ...
 └── feature/UC12/sort-by-location
```

Each use case is developed on its own feature branch, committed, pushed to GitHub, and merged into `main`.

Commit naming convention:

```text
[Abhinav]:Short description of changes
```

## Author

**Abhinav2324-tech**

GitHub: https://github.com/Abhinav2324-tech

---

*Developed as part of the BridgeLabz Core Python programming assignments.*
