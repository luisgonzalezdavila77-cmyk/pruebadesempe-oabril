# Task Management System
tareas = {
    1: {
        "id": 1,
        "title": "Exercise",
        "description": "Train for 30 minutes",
        "priority": "high",
        "status": "pending"
    },
    2: {
        "id": 2,
        "title": "Study the Bible",
        "description": "Read 3 chapters",
        "priority": "medium",
        "status": "pending"
    }
}

# =========================
# MAIN FUNCTIONS
# =========================

def register_task(tasks):
    """Registers a new task in the system"""
    id_task = int(input("Enter ID: "))
    title = input("Enter title: ")
    description = input("Enter description: ")
    priority = input("Priority (high/medium/low): ")
    status = "pending"

    tasks[id_task] = {
        "id": id_task,
        "title": title,
        "description": description,
        "priority": priority,
        "status": status
    }
    print(" Task registered successfully\n")

def list_tasks(tasks):
    """Displays all registered tasks"""
    if len(tasks) == 0:
        print("❌ No tasks registered\n")
        return
    
    print("\n TASK LIST:\n")
    for key, task in tasks.items():
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Priority: {task['priority']}")
        print(f"Status: {task['status']}")
        print("-" * 40)

def search_task(tasks):
    """Searches for a task by ID, title or status"""
    criterion = input("Search by (id/title/status): ").lower()

    if criterion == "id":
        try:
            id_search = int(input("Enter ID: "))
            found = tasks.get(id_search, None)
        except ValueError:
            print("❌ Invalid ID\n")
            return
    else:
        value = input("Enter value to search: ").lower()
        found = None
        for key, task in tasks.items():
            if criterion in task and value in task[criterion].lower():
                found = task
                break

    if found:
        print("\n✅ RESULT FOUND:")
        print(f"ID: {found['id']}")
        print(f"Title: {found['title']}")
        print(f"Description: {found['description']}")
        print(f"Priority: {found['priority']}")
        print(f"Status: {found['status']}\n")
    else:
        print("❌ Task not found\n")

def update_task(tasks):
    """Updates an existing task"""
    try:
        id_task = int(input("Enter ID of the task to update: "))
    except ValueError:
        print("❌ Invalid ID\n")
        return

    if id_task in tasks:
        print("\n Available fields:")
        print("1. Title")
        print("2. Description") 
        print("3. Priority")
        print("4. Status")
        
        option = input("Select field to update (1-4): ")
        
        if option == "1":
            tasks[id_task]["title"] = input("New title: ")
        elif option == "2":
            tasks[id_task]["description"] = input("New description: ")
        elif option == "3":
            tasks[id_task]["priority"] = input("New priority (high/medium/low): ")
        elif option == "4":
            tasks[id_task]["status"] = input("New status (pending/completed/in_progress): ")
        else:
            print("❌ Invalid option\n")
            return
            
        print("✅ Task updated successfully\n")
    else:
        print("❌ Task not found\n")

def delete_task(tasks):
    """Deletes a task from the system"""
    try:
        id_task = int(input("Enter ID to delete: "))
    except ValueError:
        print("❌ Invalid ID\n")
        return

    if id_task in tasks:
        print(f"🗑️  Are you sure you want to delete task '{tasks[id_task]['title']}'? (y/n): ")
        confirmation = input().lower()
        if confirmation == 'y':
            del tasks[id_task]
            print("✅ Task deleted successfully\n")
        else:
            print("❌ Deletion cancelled\n")
    else:
        print("❌ Task does not exist\n")

# ==========================
# MAIN MENU
# ==========================

def menu():
    """Displays and executes the main menu"""
    while True:
        print("\n" + "="*50)
        print("          TASK MANAGER")
        print("="*50)
        print("1.  Register task")
        print("2.  List tasks") 
        print("3.  Search task")
        print("4.  Update task")
        print("5.  Delete task")
        print("6.  Exit")
        print("="*50)
        
        option = input("Select an option (1-6): ").strip()
        
        if option == "1":
            register_task(tasks)
        elif option == "2":
            list_tasks(tasks)
        elif option == "3":
            search_task(tasks)
        elif option == "4":
            update_task(tasks)
        elif option == "5":
            delete_task(tasks)
        elif option == "6":
            print("\n👋 Thank you for using the Task Manager!")
            break
        else:
            print("❌ Invalid option. Try again.\n")

# ==========================
# PROGRAM START
# ==========================
if __name__ == "__main__":
    menu()