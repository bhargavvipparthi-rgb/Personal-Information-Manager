#!/usr/bin/env python3
"""
Personal Information Manager
Author: Bhargav Vipparthi
Description:
    A simple Python project to store, view, edit, and delete
    personal information such as name, age, city, and hobbies.
    Data is saved permanently in 'pim_data.json'.

    This project demonstrates Python basics like:
    - Object Oriented Programming
    - File handling with JSON
    - Command line menu-driven programs
"""

import json
import os


DATA_FILE = "pim_data.json"


class Person:
    def __init__(self, name, age, place, hobbies):
        self.name = name
        self.age = age
        self.place = place
        self.hobbies = hobbies

    def formatted(self):
        hobbies = ", ".join(self.hobbies) if self.hobbies else "None"
        return (
            f"Name    : {self.name}\n"
            f"Age     : {self.age}\n"
            f"City    : {self.place}\n"
            f"Hobbies : {hobbies}\n"
            + "-" * 40
        )


class InfoManager:
    def __init__(self, filename=DATA_FILE):
        self.filename = filename
        self.records = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for k, v in data.items():
                        self.records[k] = Person(
                            v["name"], v["age"], v["place"], v["hobbies"]
                        )
            except Exception:
                print("Error reading file. Starting fresh.")
                self.records = {}

    def save_data(self):
        data = {
            k: {
                "name": v.name,
                "age": v.age,
                "place": v.place,
                "hobbies": v.hobbies,
            }
            for k, v in self.records.items()
        }
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def add_person(self):
        name = input("Enter name: ").strip()
        age = int(input("Enter age: ").strip())
        place = input("Enter city: ").strip()
        hobbies = input("Enter hobbies (comma separated): ").split(",")
        hobbies = [h.strip() for h in hobbies if h.strip()]
        self.records[name.lower()] = Person(name, age, place, hobbies)
        print("\nRecord added successfully!")

    def view_person(self):
        name = input("Enter name to view: ").strip().lower()
        person = self.records.get(name)
        if person:
            print("\n", person.formatted())
        else:
            print("No record found for that name.")

    def edit_person(self):
        name = input("Enter name to edit: ").strip().lower()
        if name not in self.records:
            print("No record found.")
            return
        person = self.records[name]
        print("Leave blank to keep current value.\n")
        new_name = input(f"New name [{person.name}]: ").strip() or person.name
        new_age = input(f"New age [{person.age}]: ").strip()
        new_age = int(new_age) if new_age else person.age
        new_place = input(f"New city [{person.place}]: ").strip() or person.place
        new_hobbies = input(
            f"New hobbies (comma separated) [{', '.join(person.hobbies)}]: "
        ).strip()
        new_hobbies = (
            [h.strip() for h in new_hobbies.split(",")] if new_hobbies else person.hobbies
        )
        self.records.pop(name)
        self.records[new_name.lower()] = Person(new_name, new_age, new_place, new_hobbies)
        print("\nRecord updated successfully!")

    def delete_person(self):
        name = input("Enter name to delete: ").strip().lower()
        if name in self.records:
            confirm = input("Are you sure? (y/n): ").strip().lower()
            if confirm == "y":
                del self.records[name]
                print("Record deleted.")
            else:
                print("Delete cancelled.")
        else:
            print("No record found.")

    def list_all(self):
        if not self.records:
            print("No records found.")
        else:
            print("\nAll saved records:\n")
            for p in self.records.values():
                print(p.formatted())

    def run(self):
        while True:
            print(
                "\n==== Personal Information Manager ====\n"
                "1. Add Record\n"
                "2. View Record\n"
                "3. Edit Record\n"
                "4. Delete Record\n"
                "5. Show All Records\n"
                "6. Save & Exit\n"
            )
            choice = input("Enter your choice (1-6): ").strip()
            if choice == "1":
                self.add_person()
            elif choice == "2":
                self.view_person()
            elif choice == "3":
                self.edit_person()
            elif choice == "4":
                self.delete_person()
            elif choice == "5":
                self.list_all()
            elif choice == "6":
                self.save_data()
                print("\nAll data saved successfully. Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")


if __name__ == "__main__":
    app = InfoManager()
    app.run()

