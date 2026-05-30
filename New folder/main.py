while True:

    print("\n📚 AI STUDY ASSISTANT")
    print("1. Ask Question")
    print("2. Save Note")
    print("3. View Notes")
    print("4. Add Task")
    print("5. Motivation")
    print("6. Exit")

    choice = input("Enter choice: ")

    # Ask Question
    if choice == "1":

        question = input("Ask your question: ")

        print("🤖 Searching answer for:", question)

    # Save Note
    elif choice == "2":

        note = input("Write note: ")

        with open("notes.txt", "a") as file:
            file.write(note + "\n")

        print("✅ Note Saved")

    # View Notes
    elif choice == "3":

        try:
            with open("notes.txt", "r") as file:

                notes = file.read()

                print("\n📒 SAVED NOTES:")
                print(notes)

        except:
            print("❌ No notes found")

    # Add Task
    elif choice == "4":

        task = input("Enter task: ")

        with open("tasks.txt", "a") as file:
            file.write(task + "\n")

        print("✅ Task Added")

    # Motivation
    elif choice == "5":

        print("🔥 Success comes from consistency!")

    # Exit
    elif choice == "6":

        print("👋 Goodbye")
        break

    # Invalid Choice
    else:

        print("❌ Invalid Choice")