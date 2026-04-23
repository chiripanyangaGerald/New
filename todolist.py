

import os


TODO_FILE = "todos.txt"

def load_todos():
    """Load todos from file. Returns a list of todo dictionaries."""
    todos = []
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    
                    parts = line.split("|")
                    if len(parts) == 3:
                        todo = {
                            "id": int(parts[0]),
                            "description": parts[1],
                            "completed": parts[2] == "True"
                        }
                        todos.append(todo)
    return todos

def save_todos(todos):
    """Save todos to file."""
    with open(TODO_FILE, "w") as file:
        for todo in todos:
            file.write(f"{todo['id']}|{todo['description']}|{todo['completed']}\n")
    print("✓ Todos saved!")

def add_todo(todos, description):
    """Add a new todo."""
    todo_id = len(todos) + 1
    todo = {
        "id": todo_id,
        "description": description,
        "completed": False
    }
    todos.append(todo)
    print(f"✓ Added: {description}")

def view_todos(todos):
    """Show all todos."""
    if not todos:
        print("No todos yet!")
        return

    print("\nYour Todos:")
    print("-" * 40)
    for todo in todos:
        status = "✓" if todo["completed"] else "○"
        print(f"{todo['id']}. [{status}] {todo['description']}")
    print("-" * 40)

def mark_completed(todos, todo_id):
    """Mark a todo as completed."""
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completed"] = True
            print(f"✓ Marked as done: {todo['description']}")
            return True
    print("Todo not found!")
    return False

def delete_todo(todos, todo_id):
    """Delete a todo."""
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            removed = todos.pop(i)
            print(f"✓ Deleted: {removed['description']}")
            return True
    print("Todo not found!")
    return False

def show_menu():
    """Show the menu options."""
    print("\n" + "="*40)
    print("📝 SIMPLE TODO LIST")
    print("="*40)
    print("1. Add a todo")
    print("2. View all todos")
    print("3. Mark todo as done")
    print("4. Delete a todo")
    print("5. Save and exit")
    print("="*40)

def main():
    """Main app loop."""
    todos = load_todos()
    print(f"Loaded {len(todos)} todos from file!")

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            description = input("What do you need to do? ").strip()
            if description:
                add_todo(todos, description)
            else:
                print("Please enter a description!")

        elif choice == "2":
            view_todos(todos)

        elif choice == "3":
            view_todos(todos)
            try:
                todo_id = int(input("Enter todo number to mark as done: "))
                mark_completed(todos, todo_id)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "4":
            view_todos(todos)
            try:
                todo_id = int(input("Enter todo number to delete: "))
                delete_todo(todos, todo_id)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "5":
            save_todos(todos)
            print("Goodbye! 👋")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
