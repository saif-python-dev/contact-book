import json
def load_contacts():
    try:
        with open("contacts.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
def save_contacts():
    with open("contacts.json", "w") as file:
        json.dump(contacts, file)

contacts = load_contacts()
def add_contact():
    name = input("enter name: ")
    phone = input("enter phone number: ")
    contacts[name] = phone
    save_contacts()
    print("contact saved")

def view_contacts():
    if not contacts:
        print("No contacts found.")
    else:
        print("All Contacts:")
        for name, phone in contacts.items():
            print(name, ":", phone)

def search_contact():
    name = input("enter name to search: ")
    if name in contacts:
        print(name, ":", contacts[name])
    else:
        print("contact not found")

def delete_contact():
    name = input("enter name to delete: ")
    if name in contacts:
        del contacts[name]
        save_contacts()
        print("contact deleted")
    else:
        print("contact not found")

while True:
    print("\n--- Contact Book Menu ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")