# Contact Book

A beginner-friendly command-line Contact Book built with Python. It lets users
add, view, search, update, and delete contacts. Contact information is saved
locally in a CSV file, so it remains available after the program closes.

## Features

- Add a contact with name, phone number, email, and address
- View all saved contacts
- Search contacts by name or phone number
- Update an existing contact
- Delete a contact after confirmation
- Prevent duplicate phone numbers
- Store data permanently in `data/contacts.csv`

## Requirements

- Python 3.8 or later
- No external libraries required

## How to run

1. Download and extract the project ZIP.
2. Open the `Contact_Book` folder in VS Code.
3. Open the terminal in VS Code.
4. Run:

   ```bash
   python main.py
   ```

5. Select an option from the menu.

## Project structure

```text
Contact_Book/
├── main.py
├── README.md
├── .gitignore
└── data/
    └── contacts.csv
```

The CSV file is created automatically the first time the program runs.

## Concepts used

- Functions
- Lists and dictionaries
- Loops and conditional statements
- File handling
- CSV module
- Basic input validation

#Author
Poonam Rathia
