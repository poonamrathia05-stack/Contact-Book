import csv
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
CONTACTS_FILE = DATA_DIR / "contacts.csv"
FIELDNAMES = ["name", "phone", "email", "address"]


def ensure_data_file():
    """Create the data folder and CSV file if they do not exist."""
    DATA_DIR.mkdir(exist_ok=True)
    if not CONTACTS_FILE.exists():
        with CONTACTS_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_contacts():
    """Read all saved contacts from the CSV file."""
    ensure_data_file()
    with CONTACTS_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_contacts(contacts):
    """Save the complete contact list to the CSV file."""
    with CONTACTS_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(contacts)


def get_contact_details():
    """Ask the user for contact information."""
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email (optional): ").strip()
    address = input("Enter address (optional): ").strip()

    if not name or not phone:
        print("Name and phone number are required.")
        return None

    return {"name": name, "phone": phone, "email": email, "address": address}


def add_contact():
    contacts = load_contacts()
    details = get_contact_details()
    if details is None:
        return

    if any(c["phone"] == details["phone"] for c in contacts):
        print("A contact with this phone number already exists.")
        return

    contacts.append(details)
    save_contacts(contacts)
    print("Contact added successfully!")


def display_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n" + "-" * 78)
    print(f"{'Name':20} {'Phone':16} {'Email':22} Address")
    print("-" * 78)
    for contact in contacts:
        print(
            f"{contact['name'][:20]:20} "
            f"{contact['phone'][:16]:16} "
            f"{contact['email'][:22]:22} "
            f"{contact['address']}"
        )
    print("-" * 78)


def view_contacts():
    display_contacts(load_contacts())


def search_contact():
    contacts = load_contacts()
    keyword = input("Enter a name or phone number to search: ").strip().lower()
    matches = [
        c for c in contacts
        if keyword in c["name"].lower() or keyword in c["phone"].lower()
    ]
    display_contacts(matches)


def update_contact():
    contacts = load_contacts()
    phone = input("Enter the phone number of the contact to update: ").strip()

    for contact in contacts:
        if contact["phone"] == phone:
            print("Press Enter to keep the current value.")
            name = input(f"Name [{contact['name']}]: ").strip()
            new_phone = input(f"Phone [{contact['phone']}]: ").strip()
            email = input(f"Email [{contact['email']}]: ").strip()
            address = input(f"Address [{contact['address']}]: ").strip()

            if new_phone and any(
                c["phone"] == new_phone and c is not contact for c in contacts
            ):
                print("Another contact already uses that phone number.")
                return

            contact["name"] = name or contact["name"]
            contact["phone"] = new_phone or contact["phone"]
            contact["email"] = email or contact["email"]
            contact["address"] = address or contact["address"]
            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found.")


def delete_contact():
    contacts = load_contacts()
    phone = input("Enter the phone number of the contact to delete: ").strip()

    for index, contact in enumerate(contacts):
        if contact["phone"] == phone:
            confirm = input(
                f"Delete {contact['name']}? (y/n): "
            ).strip().lower()
            if confirm == "y":
                contacts.pop(index)
                save_contacts(contacts)
                print("Contact deleted successfully!")
            else:
                print("Deletion cancelled.")
            return

    print("Contact not found.")


def show_menu():
    print("\n========== CONTACT BOOK ==========")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    print("==================================")


def main():
    ensure_data_file()
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Thank you for using Contact Book!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
