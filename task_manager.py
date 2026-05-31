# ===== Importing external modules ===========

import os
from datetime import datetime

DATETIME_STRING_FORMAT = "%d %b %Y%"

def reg_user():
    """ Prompt the user for a new useername and password.
    Code will check use.txt for duplicates before registering the new user.

    Returns: None
    """
    
    new_username = input("Enter New username: ")
          
    # Check if username already exists 
    if new_username in user_credentials:
          print("Username already exists.")
          return
        
    # Prompt user to enter new password
    new_password = input("Enter New password: ")
    confirm_password = input("Confirm password: ")

    if new_password == confirm_password:
        with open("user.txt", "a") as user_file:
            user_file.write(f"\n{new_username}, {new_password}")
        user_credentials[new_username] =new_password
        print("New user registered successfuly")
    else:
        print("The passwords you entered do not match.")
        
def add_task():
    """
    Prompt the user to enter details about a new task.
    Checks if the user exists and writes the task details to tasks.txt

    Returns: None
    """
    # Prompt user to enter username of the person the task is assigned to
    username_task = input("This task is assigned to: ").strip()
    if username_task not in user_credentials:
        print("User does not exist in the system")
        return

    task_title = input("Task title: ")
    task_descrip = input("Task description: ")
    due_date = input("Due date (Day, Month, Year): ")

    assigned_date = datetime.today().strftime("%d %b %Y")

    with open("tasks.txt", "a") as task_file:
        task_file.write(f"\n{username_task}, {task_title}, {task_descrip}, {assigned_date}, {due_date}, No")
        print("Task added")

def view_all():
    """
    Opens and reads tasks saved in tasks.txt.
    Displays each tasks details in a neatly formatted and readable layout.
    
    Returns: None
    """
    
    with open("tasks.txt", "r") as file:
        for line in file:
            # Skip blank lines
            if line.strip():
                # Split line by commas and spaces to separate the details
                full_task_info = line.strip().split(", ")

                # Display the info for each task
                if len(full_task_info) >= 6:
                    print(f"\nTask: {full_task_info[1]}")
                    print(f"Assigned to: {full_task_info[0]}")
                    print(f"Task Description: {full_task_info[2]}")
                    print(f"Date Assigned: {full_task_info[3]}")
                    print(f"Due Date: {full_task_info[4]}")
                    print(f"Is Task Complete: {full_task_info[5]}")
                else:
                    # Skip broken lines without crashing
                    continue

def view_my_tasks(username_input):
    """
    Only displays tasks assigned to the currently logged in user. 
    Provides options to select a task number to mark as complete or edit details.

    Returns:
       None: Exits early if user inputs "-1" or has no tasks.
    """
    
    all_tasks = []
    with open("tasks.txt", "r") as file:
        for line in file:
            if line.strip():
                all_tasks.append(line.strip().split(", "))

    task_indices = {}
    display_num = 1
        
    for index, full_task_info in enumerate(all_tasks):
            # Check if the username of the person logged in is the same as the username you have read from the file
            if full_task_info[0] == username_input:
                print(f"\nTask Number: {display_num}")
                print(f"\nTask: {full_task_info[1]}")
                print(f"Assigned to: {full_task_info[0]}")
                print(f"Task Description: {full_task_info[2]}")
                print(f"Date Assigned: {full_task_info[3]}")
                print(f"Due Date: {full_task_info[4]}")
                print(f"Is Task Complete? : {full_task_info[5]}")

                task_indices[display_num] = index
                display_num += 1

            if display_num == 1:
                print("You have no tasks available to you.")
                return

            choice = int(input("\nEnter a task number to edit the task or enter '-1' to return to main menu: "))
            if choice == -1:
                return

            if choice in task_indices:
                target_index = task_indices[choice]
                task_info = all_tasks[target_index].strip().split(", ")

                if task_info[5].lower() == "yes":
                    print("The task is complete.")
                    return
                        
                act = input("Enter 'c' to mark complete, or 'e' to edit the task: ").lower()

                if act == 'c':
                    task_info[5] = "Yes"
                    print("Task marked as complete.")

                elif act == 'e':
                    # Present with both options and be able to edit one or both
                    print("Choose task to edit: ")
                    print("Leave blank and press enter to keep current values.")

                    new_user = input(f"Enter username (current: {task_info[0]}): ").strip()
                    new_date = input(f"Enter new due date (currrent: {task_info[4]}): ").strip()

                    if new_user:
                        task_info[0] = new_user
                    if new_date:
                        task_info[4] = new_date

                    print("The task details have been updated.")

                # Save new info back to tasks.txt
                with open("tasks.txt", "w") as file:
                    for task in all_tasks:
                        file.write(", ".join(task) + "\n")
            else:
                print("That is an invalid task choice.")

def view_completed_tasks():
    """
    Reads all tasks from tasks.txt and displays tasks marked as complete only.
    Returns: None
    """
    with open("tasks.txt", "r") as file:
        for line in file:
            if line.strip():
                full_task_info = line.strip().split(", ")

                if len(full_task_info) >= 6 and full_task_info[5].strip().lower() == "yes":
                    # Print out task details
                    print(f"Task Title: {full_task_info[1]}")
                    print(f"Assigned To: {full_task_info[0]}")
                    print(f"Task Description: {full_task_info[2]}")
                    print(f"Date Assigned: {full_task_info[3]}")
                    print(f"Due Date: {full_task_info[4]}")
                    print(f"Task Complete: {full_task_info[5]}")

def delete_a_task():
    """
    Prompts user to enter task row number they want to delete and deletes that from task.txt.
    This writes the updated task back to the storage file.

    Returns: None
    """
    with open("tasks.txt", "r") as file:
        lines = file.readlines()

    for i, line in enumerate(lines, 1):
        print(f"[{i}] {line.strip()}")

    choice = int(input("\nEnter row number of task you want to delete: ")) - 1
    if 0 <= choice < len(lines):
        deleted_task = lines.pop(choice)
        with open("tasks.txt", "w") as file:
            file.writelines(lines)
        print(f"Was successfully deleted")
    else:
        print("Invalid selection")
            
def display_statistics():
    """
    Read the info in task_overview.txt and user_overview.txt.
    Displays the report on screen for the admin user.

    Returns: None
    """
    with open("task_overview.txt", "r") as task_file:
        print(task_file.read())

    print("\n" + "=" * 25)
    with open("user_overview.txt", "r") as user_file:
        print(user_file.read())

def generate_reports():
    """
    Calculates data regarding tasks and users from text files.
    It writes summaries to "task.overview.txt" and user_overview.txt".

    Returns: None
    """
    from datetime import datetime
    current_date = datetime.today()

    # Read tasks data
    tasks = []
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as file:
            tasks = [line.strip().split(", ") for line in file if line.strip()]

    # Read users data
    users = []
    if os.path.exists("user.txt"):
        with open("user.txt", "r") as file:
            users = [line.strip().split(", ") for line in file if line.strip()]

       # Task_overview.txt data calculations
        total_num_of_tasks = len(tasks)
        completed_tasks = sum(1 for task in tasks if len(task) >= 6 and task[5].lower() == "yes")
        uncompleted_tasks = total_num_of_tasks - completed_tasks
        overdue_tasks = 0

        current_date = datetime.today()

        for task in tasks:
            if len(task) >= 6 and task[5].lower() != "yes":
                # Check if overdue
                try:
                    due_date = datetime.strptime(task[4], "%d %b %Y")
                    if due_date < current_date:
                        overdue_tasks += 1
                except ValueError:
                    pass

        percentage_incomplete = (uncompleted_tasks / total_num_of_tasks * 100) if total_num_of_tasks > 0 else 0
        percentage_overdue = (overdue_tasks / total_num_of_tasks * 100) if total_num_of_tasks > 0 else 0

        with open("task_overview.txt", "w") as third_file:
            third_file.write(f"Total tasks: {total_num_of_tasks}\nCompleted task: {completed_tasks}\n")
            third_file.write(f"Number of uncompleted tasks: {uncompleted_tasks}\nOverdue tasks: {overdue_tasks}\n")
            third_file.write(f"Percentage of incomplete tasks: {percentage_incomplete:.2f}%\nPercetage Overdue: {percentage_overdue}%\n")

        # User_overview.txt data calculations
        total_users = len(users)
        
        with open("user_overview.txt", "w") as fourth_file:
            fourth_file.write(f"Total number of users registered: {total_users}")
            fourth_file.write(f"Total number of tasks generated and tracked: {total_num_of_tasks}")

            # Loop through every user one by one
            for username in users:
                user_total_num_tasks = 0
                user_completed_tasks = 0
                user_incomplete_tasks = 0
                user_overdue_tasks = 0

                for task in tasks:
                    if task[0] == username[0]:
                        user_total_num_tasks += 1

                        # Check if it is completed
                        if len(task) >= 6 and task[5].lower() == "yes":
                            user_completed_tasks =+ 1
                        else:
                            user_incomplete_tasks += 1

                            # Check if it is overdue
                            # You must safely date check
                        try:
                            task_due_date = datetime.strptime(task[4].strip(), "%d %b %Y")
                            if task_due_date < current_date:
                                user_overdue_tasks += 1
                        except(ValueError, IndexError):
                            try:
                                # In case the columns shifted, try index 3
                                task_due_date = datetime.strptime(task[3].strip(), "%d %b %Y")
                                if task_due_date < current_date:
                                    user_overdue_tasks += 1
                            except (ValueError, IndexError):
                                pass
                                # Pass if its an unreadable text like "No" 
                                                              

                # Calculate percentages
                if user_total_num_tasks > 0:
                    percentage_assigned = (user_total_num_tasks / total_num_of_tasks) * 100
                    percentage_completed = (user_completed_tasks / user_total_num_tasks) * 100
                    percentage_incomplete = (user_incomplete_tasks / user_total_num_tasks) * 100
                    percentage_overdue = (user_overdue_tasks / user_total_num_tasks) * 100
                else:
                    percentage_assigned = 0
                    percentage_completed = 0
                    percentage_incomplete = 0
                    percentage_overdue = 0

                # Write the data to file
                fourth_file.write(f"\nUser: {username}\n")
                fourth_file.write(f" 1. Total number of tasks assigned: {user_total_num_tasks}\n")
                fourth_file.write(f" 2. Percentage of all tasks assigned to user: {percentage_assigned:.2f}%\n")
                fourth_file.write(f" 3. Percentage of completed assigned tasks: {percentage_completed:.2f}%\n")
                fourth_file.write(f" 4. Percentage of assigned tasks still incomplete: {percentage_incomplete:.2f}%\n")
                fourth_file.write(f" 5. Percentage of tasks assigned to user but not yet completed and are overdue: {percentage_overdue:.2f}%\n")

                print("\nReport generated successfully")

# ==== Login Section ====
user_credentials = {}

# Ensure the file exists so the code doesnt crash
if not os.path.exists("user.txt"):
    with open("user.txt", "w") as f:
        f.write("admin, adm1n\n")

with open("user.txt", "r") as user_file:
    for line in user_file:
        if line.strip():
            username, password = line.strip().split(", ")
            user_credentials[username] = password

# Loop until a valid username and password are provided
logged_in = False
while not logged_in:
    user = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if user in user_credentials and user_credentials[user] == password:
        print("\nLogin successful")
        logged_in = True
    else:
        print("Invalid username or password. Try again.\n")

while True:
    # Present the menu to the user and
    # make sure that the user input is converted to lower case.
    if user == "admin":
        menu = input(
        '''Select one of the following options:
r - register a user
a - add task
va - view all tasks
vm - view my tasks
vc - view completed tasks
del - delete tasks
ds - display statistics
gr - generate reports
e - exit
: '''
    ).lower()

    else:
    # Menu displayed to non-admin users
        menu = input('''\nPlease select one of the following options:
a - add task
va - view all tasks
vm - view my tasks
e - exit
: ''').lower()

    if menu == 'r' and user == "admin":
        reg_user()

    elif menu == 'a':
        add_task()

    elif menu == 'va':
        view_all()

    elif menu == 'vm':
        view_my_tasks(user)
        
    elif menu == 'vc':
        view_completed_tasks()

    elif menu == 'del':
        delete_a_task()

    elif menu == 'gr' and user == 'admin':
        generate_reports()

    elif menu == 'ds' and user == 'admin':
        generate_reports()    # Updates the files so it displays current results
        display_statistics()  # Display on screen

    elif menu == 'e':
        print('Goodbye!!!')
        exit()

    else:
        print("You have entered an invalid input. Please try again")
