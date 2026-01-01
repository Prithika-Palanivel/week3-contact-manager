# Contact Management System
# Week 3 Assessment – Functions & Dictionaries
# Name: Prithika P

import json
import re
from datetime import datetime
import csv
import os

FILE_NAME = "contacts_data.json"

def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    return digits if len(digits) == 10 else None

def validate_email(email):
    return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email)

def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Enter phone number: ")
    phone = validate_phone(phone)
    if not phone:
        print("Invalid phone number.")
        return

    email = input("Enter email (optional): ").strip()
    if email and not validate_email(email):
        print("Invalid email.")
        return

    contacts[name] = {
        "phone": phone,
        "email": email,
        "created": datetime.now().isoformat()
    }
    save_contacts(contacts)
    print("Contact added successfully.")

def search_contact(contacts):
    term = input("Search name: ").lower()
    for name, info in contacts.items():
        if term in name.lower():
            print(name, "->", info)

def update_contact(contacts):
    name = input("Enter contact name to update: ")
    if name in contacts:
        phone = input("New phone number: ")
        phone = validate_phone(phone)
        if phone:
            contacts[name]["phone"] = phone
        save_contacts(contacts)
        print("Contact updated.")
    else:
        print("Contact not found.")

def delete_contact(contacts):
    name = input("Enter contact name to delete: ")
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print("Contact deleted.")
    else:
        print("Contact not found.")

def display_contacts(contacts):
    if not contacts:
        print("No contacts found.")
    for name, info in contacts.items():
        print(name, "-", info["phone"])

def export_csv(contacts):
    with open("contacts.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone", "Email"])
        for name, info in contacts.items():
            writer.writerow([name, info["phone"], info["email"]])
    print("Exported to CSV.")

def menu():
    contacts = load_contacts()
    while True:
        print("""
1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View Contacts
6. Export CSV
7. Exit
""")
        choice = input("Enter choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            display_contacts(contacts)
        elif choice == "6":
            export_csv(contacts)
        elif choice == "7":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()
