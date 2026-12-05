import json
import os

FILE_NAME = "contacts.json"

# Load contacts from JSON file
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return {}
    with open(FILE_NAME, "r") as file:
        return json.load(file)

# Save contacts to JSON file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# 1. Add a new contact
def add_contact(contacts):
    name = input("Enter contact name: ").strip().title()
    if name in contacts:
        print("Contact already exists!\n")
        return
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print(f"Contact '{name}' added successfully!\n")

# 2. View all contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts saved yet.\n")
        return
    print("\n--- Saved Contacts ---")
    for name, info in contacts.items():
        print(f"Name: {name} | Phone: {info['phone']} | Email: {info['email']}")
    print("----------------------\n")

# 3. Search for a contact
def search_contact(contacts):
    query = input("Enter name to search: ").strip().title()
    if query in contacts:
        info = contacts[query]
        print(f"\nFound -> Name: {query} | Phone: {info['phone']} | Email: {info['email']}\n")
    else:
        print("Contact not found.\n")

# 4. Delete a contact
def delete_contact(contacts):
    name = input("Enter name to delete: ").strip().title()
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print(f"Contact '{name}' deleted.\n")
    else:
        print("Contact not found.\n")

def main():
    contacts = load_contacts()
    while True:
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()