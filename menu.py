from InquirerPy import inquirer

def user_menu():
    choice = inquirer.select(
    message = "Welcome to Task Forge 💾",
    choices = [
        "Sign Up",
        "Login",
        "Exit"
        ],default = "Sign Up",
        qmark="",
    ).execute()
            
    return choice

def user_task():
    task_choice = inquirer.select(
        message = "Choose the option 📁",
        choices = [
            "Add Task",
            "View Tasks",
            "View Daily Tasks",
            "Search Task",
            "Search Category",
            "Search Priority",
            "Show Pending Tasks",
            "Update Task Status",
            "Delete Task",
            "Custom Date Report",
            "About",
            "Exit"
        ],default = "Add Task",
        qmark = ""
    ).execute()

    return task_choice

def task_choice():
    task_choice = inquirer.select(
        message = "Select Task Type",
        choices = ["Normal",
            "Daily",
            "Go back"],
        qmark = "",default = "Normal"
        ).execute()
        
    return task_choice

def user_category():
    category_choice = inquirer.select(
        message = "Choose Category",
        choices = [
            "Study",
            "Personal",
            "Work",
            "Shopping",
            "Health",
            "Other",
            "Go back"
        ],default = "Study",
        qmark = ""
    ).execute()

    return category_choice

def user_priority():
    priority_choice = inquirer.select(
        message = "Choose Priority",
        choices = [
            "High",
            "Medium",
            "Low",
            "Go back"
        ],default = "High",
        qmark = ""
    ).execute()

    return priority_choice

def confirm_action():
    answer = inquirer.select(
        message="Are you sure ?",
        choices = [
            "Yes",
            "No"
        ],default = "No",
        qmark = ""
    ).execute()

    return answer

def daily_task():
    action = inquirer.select(
        message="Choose an option",
        choices=[
            "Mark Task Completed",
            "Go back"
        ],qmark="",default = "Go back"
    ).execute()

    return action
