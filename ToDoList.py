# =========================================================
# PROGRAM TITLE: My To-Do List Manager
# DESCRIPTION: Demonstration of Array/List Operations in Python
# =========================================================

# ---------------------------------------------------------
# UTILITY & HELPER FUNCTIONS
# ---------------------------------------------------------


# Input Wrapper Function
def userinput(prompt):
    return input(prompt)


# OPERATION: SEARCH (Linear Search Logic)
# Time Complexity: O(n)
def get_index(items):
    search = userinput("🔍 Enter the search term: ").lower()

    # Traversing through the list to search for a partial or full match
    for index, item in enumerate(items):
        if search in item.lower():
            return index  # Returns the exact 0-based index if found

    return -1  # Returns -1 if item is not found


# OPERATION: TRAVERSAL
# Time Complexity: O(n)
def display_todo(items):
    if not items:
        print("📭 No items in the to-do list.")
    else:
        print("\n📋 To-Do List:")

        # Traverses all elements using enumerate to show human-readable numbering (index + 1)
        for index, item in enumerate(items):
            print(f"{index + 1}. {item}")


# ---------------------------------------------------------
# DATA & ARRAY OPERATIONS
# ---------------------------------------------------------


# Helper function to capture user name
def getname():
    return userinput("👤 Enter your name: ")


# OPERATION: ADD (Insertion)
# Time Complexity: O(1)
def add_todo_item(items):
    item = userinput("📝 Enter a new to-do item: ")

    # Appends new element to the end of the array
    items.append(item)

    print(f"✅ Added '{item}' to the to-do list.")


# OPERATION: UPDATE & ACCESS
# Time Complexity: O(1) for Direct Access/Assignment
def update_todo(items):
    display_todo(items)

    if not items:
        return

    print("✏️ Please enter the number of the to-do you want to update.")

    try:
        # Converts 1-based user input into a 0-based index
        index = int(userinput("To-do number: ")) - 1

        # Bounds checking to ensure valid access
        if 0 <= index < len(items):
            new_todo = userinput("📝 Enter the new to-do: ")

            # Direct index access and modification
            items[index] = new_todo

            print("✅ To-do updated!")
        else:
            print("❌ Invalid to-do number.")
    except ValueError:
        print("❌ Please enter a valid number.")


# OPERATION: SEARCH
# Time Complexity: O(n)
def search_todo(items):
    index = get_index(items)

    # OPERATION: ACCESS via index
    if index != -1:
        print(f"🔍 Found: {items[index]}")  # Direct element access using items[index]
        print(f"📌 Item number: {index + 1}")
    else:
        print("❌ To-do not found.")


# OPERATION: REMOVE (Deletion)
# Time Complexity: O(n) due to shifting remaining elements
def delete_todo(items):
    display_todo(items)

    if not items:
        return

    try:
        index = int(
            userinput(
                "🗑️ Enter the item number of the to-do you want to remove: "
            )
        ) - 1

        if 0 <= index < len(items):
            # Removes and returns element at specified index
            removed = items.pop(index)

            print(f"✅ Removed: {removed}")
        else:
            print("❌ Invalid to-do number.")
    except ValueError:
        print("❌ Please enter a valid number.")


# ---------------------------------------------------------
# MAIN MENU CONTROLLER
# ---------------------------------------------------------

# Initializing an empty Python list / array
to_do = []


def main():
    print("=" * 40)
    print("        📋 MY TO-DO LIST MANAGER")
    print("=" * 40)

    name = getname()

    # Interactive menu-driven loop (Bonus requirement)
    while True:
        print(f"\n👋 Hi, {name}!")
        print("✨ What would you like to do?\n")

        print("""
╔══════════════════════════════════════╗
║          📋 TO-DO LIST MENU          ║
╠══════════════════════════════════════╣
║  📝 1. Add To-Do                     ║
║  ✏️  2. Update To-Do                  ║
║  🔍 3. Search To-Do                  ║
║  🗑️  4. Delete To-Do                 ║
║  📋 5. Display To-Dos                ║
║  🚪 6. Exit                          ║
╚══════════════════════════════════════╝
""")

        choice = userinput("👉 Enter your choice: ")

        if choice == "6":
            print("\n👋 EXITING...")
            print("💾 Thanks for using My To-Do List Manager!")
            break

        elif choice == "1":
            print("\n📝 ADD NEW TO-DO")
            add_todo_item(to_do)

        elif choice == "2":
            print("\n✏️ UPDATE TO-DO")
            update_todo(to_do)

        elif choice == "3":
            print("\n🔍 SEARCH TO-DO")
            search_todo(to_do)

        elif choice == "4":
            print("\n🗑️ DELETE TO-DO")
            delete_todo(to_do)

        elif choice == "5":
            print("\n📋 YOUR TO-DO LIST")
            display_todo(to_do)

        else:
            print("\n❌ Invalid choice! Please choose 1-6.")


# Entry point to start the application
main()