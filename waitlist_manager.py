"""
waitlist_manager.py
Assignment #2: Waitlist Manager

Run this file directly to use the interactive CLI:
    python waitlist_manager.py
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    """A single node in the singly linked list."""
    name: str
    next: Optional["Node"] = None


class LinkedList:
    """Singly linked list to manage a customer waitlist."""

    def __init__(self) -> None:
        self.head: Optional[Node] = None

    # Step 7
    def add_front(self, name: str) -> str:
        """Add a new customer to the front (as VIP)."""
        new_node = Node(name, self.head)
        self.head = new_node
        return f"{name} added to the front of the waitlist"

    # Step 9
    def add_end(self, name: str) -> str:
        """Add a new customer to the end (general)."""
        new_node = Node(name)
        if self.head is None:
            self.head = new_node
            return f"{name} added to the end of the waitlist"
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = new_node
        return f"{name} added to the end of the waitlist"

    # Step 10
    def remove(self, name: str) -> str:
        """Remove a customer by name. If not found, return '<name> not found'."""
        if self.head is None:
            return f"{name} not found"

        # If the head is the one to remove
        if self.head.name == name:
            self.head = self.head.next
            return f"Removed {name} from the waitlist"

        # Otherwise search the list
        prev = self.head
        cur = self.head.next
        while cur is not None:
            if cur.name == name:
                prev.next = cur.next
                return f"Removed {name} from the waitlist"
            prev, cur = cur, cur.next

        return f"{name} not found"

    # Step 8
    def print_list(self) -> None:
        """Print the current waitlist in order from head to end."""
        if self.head is None:
            print("The waitlist is empty")
            return

        print("Current waitlist:")
        cur = self.head
        while cur is not None:
            print(f"- {cur.name}")
            cur = cur.next


# Step 11–12: Command-line interface
def waitlist_manager() -> None:
    waitlist = LinkedList()

    MENU = (
        "--- Waitlist Manager ---\n"
        "1. Add customer to front\n"
        "2. Add customer to end\n"
        "3. Remove customer by name\n"
        "4. Print waitlist\n"
        "5. Exit\n"
    )

    while True:
        try:
            print(MENU, end="")
            choice = input("Choose an option (1–5): ").strip()
            if choice == "1":
                name = input("Enter customer name to add to front: ").strip()
                if name:
                    msg = waitlist.add_front(name)
                    print(msg)
                else:
                    print("Name cannot be empty.")
            elif choice == "2":
                name = input("Enter customer name to add to end: ").strip()
                if name:
                    msg = waitlist.add_end(name)
                    print(msg)
                else:
                    print("Name cannot be empty.")
            elif choice == "3":
                name = input("Enter customer name to remove: ").strip()
                if name:
                    msg = waitlist.remove(name)
                    print(msg)
                else:
                    print("Name cannot be empty.")
            elif choice == "4":
                waitlist.print_list()
            elif choice == "5":
                print("Exiting waitlist manager.")
                break
            else:
                print("Please enter a number from 1 to 5.")
            print()  # blank line between interactions
        except (KeyboardInterrupt, EOFError):
            print("\nExiting waitlist manager.")
            break


if __name__ == "__main__":
    waitlist_manager()

# -------------------------
# Design Memo (200–300 words)
# See separate 'design_memo.txt' for a clean copy or keep this comment here.
# -------------------------
