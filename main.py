import time
from report_manager import generate_report
from authentication import register,login
from menu import user_menu,user_task
from task_manager import (add_task,view_tasks,search_tasks,search_category,search_priority,pending_tasks,update_status,delete_task,show_daily_tasks)
from summary import (calculate_summary,show_summary)
from colors import RED,BLUE,BOLD,YELLOW,RESET

try:
    print()
    print("="*150)
    for i in """      

                                                    ╶┬╴╭─╮╭─╮╷╭ ╭─╴╭─╮╭─╮╭─╴╭─╴ ╷ ╷╶╮  ╭─╮
                                                     │ ├─┤╰─╮├┴╮├╴ │ │├┬╯│╶╮├╴  │╭╯ │  │││
                                                     ╵ ╵ ╵╰─╯╵ ╵╵  ╰─╯╵╰╴╰─╯╰─╴ ╰╯ ╶┴╴╵╰─╯

""":
        print(i,end="",flush=True)
        time.sleep(0.005)
    print()
    print("="*150)
    print()
    print()
    choice = user_menu()

    if choice == "Sign Up":
        username, user_id = register()
        if username == "back":
            print()
            print(f"{RED}Exiting Program ❌{RESET}")
            print()
            exit()
    elif choice == "Login":
        username, user_id = login()
        if username == "back":
            print()
            print(f"{RED}Exiting Program ❌{RESET}")
            print()
            exit()
        if user_id == "Wrong":
            print()
            print(f"{RED}3 unsuccessful attempts. Exiting program... ❌{RESET}")
            print()
            exit()

    else:
        print()
        print("Thank you for using Task Forge 👋🏼")
        print()
        print(f"{YELLOW}Have a good day...{RESET}")
        print()
        exit()

    task_file = f"users/{username}-{user_id}.txt"

    print()
    for i in range(101):
        print(f"{BLUE}\rLoading... {i}%{RESET}", end="", flush=True)
        time.sleep(0.015)

    print("\r" + " " * 30, end="", flush=True)
    print("\r", end="",flush=True)  
    print()
    print()
    print("=" * 81)
    print()
    print(f"                                     {BOLD}MENU{RESET}")
    print()
    print("=" * 81)
    print()

    summary = calculate_summary(username,task_file)

    def pause():
        print()
        input("Press Enter to continue...")
        print()

    def show_help():
        print()
        print("=" * 54)
        print()
        print(f"                 {BLUE}ABOUT TASK FORGE{RESET}")
        print()
        print("=" * 54)
        print()
        print("Task Forge v1.0 📈")
        print()
        print("""A terminal-based task management app to add, track\n
search, and report on your daily tasks.""")
        print()
        print("Author  : SHRI RAM N")
        print()
        print("Version : 1.0")
        print()
        print("=" * 54)

    show_summary(summary)
    pause()


    while True:
        user_choice = user_task()
        if user_choice == "Add Task":
            add_task(task_file)
            pause()
        elif user_choice == "View Tasks":
            view_tasks(task_file)
            pause()
        elif user_choice == "View Daily Tasks":
            show_daily_tasks(task_file)
            pause()
        elif user_choice == "Search Task":
            search_tasks(task_file)
            pause()
        elif user_choice == "Search Category":
            search_category(task_file)
            pause()
        elif user_choice == "Search Priority":
            search_priority(task_file)
            pause()
        elif user_choice == "Show Pending Tasks":
            pending_tasks(task_file)
            pause()
        elif user_choice == "Update Task Status":
            update_status(task_file)
            pause()
        elif user_choice == "Delete Task":
            delete_task(task_file)
            pause()
        elif user_choice == "About":
            show_help()
            pause()
        elif user_choice == "Custom Date Report":
            generate_report(task_file,username)
            pause()
        elif user_choice == "Exit":
            print()
            print("="*150+"\n")
            print(f"""                                                      
                                                        Thank you for using {YELLOW}TASK FORGE 👋🏼 !{RESET}\n
                                                              Have a Productive Day...\n
                                                        Feel free to save your daily tasks.\n\n""")
            print("="*150+"\n")
            exit()
        else:
            continue

except KeyboardInterrupt:
    print()
    print()
    print(f"{YELLOW}Goodbye 👋 — Task Forge closed safely.{RESET}")
    print()

