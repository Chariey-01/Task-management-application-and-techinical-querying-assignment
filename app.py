# Import the sqlite3 module
# sqlite3 is built into Python though but we installed it i think because we use pyhton3 dk
import sqlite3


# CONNECTING TO THE DATABASE => If tasks.db does not exist, SQLite creates it automatically.
connection = sqlite3.connect("tasks.db")

# Create a cursor object.=>The cursor is responsible for executing SQL statements.
cursor = connection.cursor()


# CREATE THE TABLE
# IF NOT EXISTS prevents SQLite from creating the table again if it already exists.
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
""")

# Save the table to the database.
connection.commit()

# MENU
while True:

    print("\n~~~~~~~Task Manager ~~~~~~")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Complete")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nChoose an option: ")

    # ADD TASK
    if choice == "1":

        # Ask the user for a task title.
        title = input("Enter task title: ")

        # Insert the task into the database.
        # The ? placeholder helps prevent SQL Injection.
        cursor.execute(
            "INSERT INTO tasks(title) VALUES(?)",
            (title,)
        )

        # Save the changes.
        connection.commit()

        print("Task added successfully.")

    # VIEW TASKS
    elif choice == "2":

        # Retrieve every task from the database.
        cursor.execute("SELECT * FROM tasks")

        # fetchall() returns every matching row.
        tasks = cursor.fetchall()

        # If there are no tasks, tell the user.
        if len(tasks) == 0:
            print("No tasks found.")

        else:
            print("\nTasks")

            # Display each task.
            for task in tasks:

                task_id = task[0]
                title = task[1]
                completed = task[2]

                # Convert 0 and 1 into readable text.
                if completed == 0:
                    status = "Not Completed"
                else:
                    status = "Completed"

                print(f"{task_id}. {title} - {status}")

    # UPDATE TASK
    elif choice == "3":

        task_id = input("Enter task ID: ")

        # Update the completed column.
        cursor.execute(
            """
            UPDATE tasks
            SET completed = 1
            WHERE id = ?
            """,
            (task_id,)
        )

        connection.commit()

        print("Task updated successfully.")

    # DELETE TASK
    elif choice == "4":

        task_id = input("Enter task ID: ")

        cursor.execute(
            """
            DELETE FROM tasks
            WHERE id = ?
            """,
            (task_id,)
        )

        connection.commit()

        print("Task deleted successfully.")

    # EXIT PROGRAM
    elif choice == "5":

        print("Closing application...")

        # Close the database connection.
        # This releases the database and frees system resources.
        connection.close()

        print("Database connection closed.")
        print("Ciao!")

        break

    # INVALID OPTION
    else:
        print("Invalid option. Please try again.")