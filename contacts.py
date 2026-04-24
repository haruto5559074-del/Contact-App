# Simple Contact Manager

contacts = {}  # Dictionary to store contacts

def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    print(f"Contact '{name}' added successfully!\n")

def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"{name}'s phone number: {contacts[name]}\n")
    else:
        print(f"Contact '{name}' not found.\n")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print(f"Contact '{name}' deleted successfully!\n")
    else:
        print(f"Contact '{name}' not found.\n")

while True:
    print("✔ Add contact")
    print("✔ Search contact")
    print("✔ Delete contact")
    print("✔ Exit")

    choice = input("Choose an option: ").lower()
    
    if choice == "add contact":
        add_contact()
    elif choice == "search contact":
        search_contact()
    elif choice == "delete contact":
        delete_contact()
    elif choice == "exit":
        print("Exiting program.")
        break
    else:
        print("Invalid option. Try again.\n")
