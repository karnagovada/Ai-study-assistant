while True:
    print("1. Ask Question")
    print("2. Save Note")
    print("3. Add Task")
    print("4. Motivation")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        question = input("Ask: ")
        print("Searching answer...")
    
    elif choice == "2":
        note = input("Write note: ")
    
    elif choice == "3":
        task = input("Enter task: ")
    
    elif choice == "4":
        print(random_quote())

    elif choice == "5":
        break