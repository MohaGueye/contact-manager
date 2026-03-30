#!/usr/bin/env python3
"""
Simple Contact Management System
Features:
- Contact class with name and phone
- All contacts stored in a doubly linked list (forward/backward display)
- Hash table (dict) for quick lookup by exact name (case-insensitive)
- Naive substring search for keyword matching
- Text menu for basic operations
"""

from dataclasses import dataclass

@dataclass
class Contact:
    name: str
    phone: str

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Node:
    def __init__(self, contact: Contact):
        self.contact = contact
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None

    def append(self, contact: Contact) -> Node:
        node = Node(contact)
        if not self.head:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        return node

    def iterate_forward(self):
        cur = self.head
        while cur:
            yield cur.contact
            cur = cur.next

    def iterate_backward(self):
        cur = self.tail
        while cur:
            yield cur.contact
            cur = cur.prev


class ContactManager:
    def __init__(self):
        self.list = DoublyLinkedList()
        # Use lowercase name as key; allow multiple contacts with same name
        self.name_index: dict[str, list[Contact]] = {}

    def add_contact(self, name: str, phone: str):
        contact = Contact(name=name, phone=phone)
        self.list.append(contact)
        key = name.lower()
        self.name_index.setdefault(key, []).append(contact)
        return contact

    # Naive substring search (case-insensitive)
    @staticmethod
    def contains_substring(text: str, pattern: str) -> bool:
        if pattern == "":
            return True
        t = text.lower()
        p = pattern.lower()
        n, m = len(t), len(p)
        if m > n:
            return False
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if t[i + j] != p[j]:
                    match = False
                    break
            if match:
                return True
        return False

    def search_by_keyword(self, keyword: str) -> list[Contact]:
        matches = []
        for contact in self.list.iterate_forward():
            if self.contains_substring(contact.name, keyword):
                matches.append(contact)
        return matches

    def search_by_name(self, name: str) -> list[Contact]:
        return self.name_index.get(name.lower(), [])

    def view_all_forward(self) -> list[Contact]:
        return list(self.list.iterate_forward())

    def view_all_backward(self) -> list[Contact]:
        return list(self.list.iterate_backward())


def main():
    cm = ContactManager()

    menu = """
1. Add Contact
2. Search by Keyword
3. Search by Exact Name
4. View All (Forward)
5. View All (Backward)
6. Exit
"""

    try:
        while True:
            print(menu)
            option = input("Enter option: ").strip()
            if option == "1":
                name = input("Name: ").strip()
                phone = input("Phone: ").strip()
                cm.add_contact(name, phone)
                print("\nContact added.\n")
            elif option == "2":
                keyword = input("Search keyword: ").strip()
                results = cm.search_by_keyword(keyword)
                if results:
                    for c in results:
                        print("Match found:", c)
                else:
                    print("No matches found.")
                print()
            elif option == "3":
                name = input("Name to search: ").strip()
                results = cm.search_by_name(name)
                if results:
                    for c in results:
                        print("Found:", c)
                else:
                    print("No contact with that exact name.")
                print()
            elif option == "4":
                print("\nContacts (Forward):")
                forward = cm.view_all_forward()
                if not forward:
                    print("(none)")
                for c in forward:
                    print(c)
                print()
            elif option == "5":
                print("\nContacts (Backward):")
                backward = cm.view_all_backward()
                if not backward:
                    print("(none)")
                for c in backward:
                    print(c)
                print()
            elif option == "6":
                print("Exiting.")
                break
            else:
                print("Invalid option. Please choose 1-6.\n")
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")


if __name__ == "__main__":
    main()