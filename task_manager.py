from datetime import (date,datetime)
from file_handler import (load_tasks,save_tasks)
from menu import (user_category,user_priority,task_choice,daily_task,confirm_action)
from validation import (task_validation,get_task_id,due_date)
from colors import RED,GREEN,BLUE,RESET

def title():
    print("="*95)
    print(
        f"{'ID':<5}"
        f"{'Category':<10}"
        f"{'Priority':<10}"
        f"{'Status':<10}"
        f"{'Created':<12}"
        f"{'Due':<12}"
        f"{'Completed':<15}"
        f"{'Type':<10}"
        f"{'Task'}"
    )
    print("="*95)
    print()

def display_task(task_list):
    print(
        f"{task_list[0]:<5}"
        f"{task_list[2]:<10}"
        f"{task_list[3]:<10}"
        f"{task_list[4]:<10}"
        f"{task_list[5]:<12}"
        f"{task_list[6]:<12}"
        f"{task_list[7]:<15}"
        f"{task_list[8]:<10}"
        f"{task_list[1]}"
    )

def add_task(task_file):
    print()
    tasks = load_tasks(task_file)
    if len(tasks) == 0:
        ID = 1
    else:
        task_list = tasks[-1].strip().split("|")
        ID = int(task_list[0])+1
    name = task_validation()
    if name == None:
        return
    print()
    print()
    task_type = task_choice()
    if task_type == "Go back":
            return
    elif task_type=="Normal":
        due = due_date().strftime("%d-%m-%Y")
    else:
        due = "None"
    print()
    Category = user_category()
    if Category == "Go back":
        return
    print()
    Priority = user_priority()
    if Priority == "Go back":
        return
    Status = "Pending"
    today = date.today().strftime("%d-%m-%Y")
    completed_date = "None"
    last_completed = "None"
    data = f"{ID}|{name}|{Category}|{Priority}|{Status}|{today}|{due}|{completed_date}|{task_type}|{last_completed}\n"
    tasks.append(data)
    save_tasks(tasks,task_file)
    print()
    print(F"{GREEN}Task added Successfully ✅ !{RESET}")

def view_tasks(task_file):
    tasks = load_tasks(task_file)

    if len(tasks) > 0:
        print()
        title()
        for task in tasks:
            task_list = task.strip().split("|")
            display_task(task_list)
        print()
        print(f"{BLUE}Total: {len(tasks)} tasks{RESET}")

    else:
        print()
        print(f"{RED}No tasks to view ❌{RESET}")

def search_tasks(task_file):
    tasks = load_tasks(task_file)
    found = False
    if len(tasks)>0:
        search_task = task_validation()
        if search_task == None:
            return
        print()
        for task in tasks:
            task_list = task.strip().split("|")
            if search_task.lower() in task_list[1].lower():
                if not found:
                    print()
                    title()
                display_task(task_list)
                found = True
        if not found:
            print(f"{RED}Task not found ❌{RESET}")
        
    else:
        print()
        print(f"{RED}No tasks to search ❌{RESET}")

def search_category(task_file):
    while True:
        tasks = load_tasks(task_file)
        found = False
        if len(tasks)>0:
            print()
            search_categories = user_category()
            if search_categories == "Go back":
                return
            for task in tasks:
                task_list = task.strip().split("|")
                if search_categories == task_list[2]:
                    if not found:
                        print()
                        title()
                    display_task(task_list)
                    found = True
            if found:
                break
            else:
                print()
                print(f"{RED}No Tasks in the Given Category ❌{RESET}")
                continue
        else:
            print()
            print(f"{RED}No categories to search ❌{RESET}")
            break

def search_priority(task_file):
    while True:
        tasks = load_tasks(task_file)
        found = False
        if len(tasks)>0:
            print()
            search_priorities = user_priority()
            if search_priorities == "Go back":
                return
            for task in tasks:
                task_list = task.strip().split("|")
                if search_priorities == task_list[3]:
                    if not found:
                        print()
                        title()
                    display_task(task_list)
                    found = True
            if found:
                break
            if not found:
                print()
                print(f"{RED}No Tasks in the Given Priority ❌{RESET}")
        
        else:
            print()
            print(f"{RED}No Priorities to search ❌{RESET}")
            break

def pending_tasks(task_file):
    tasks = load_tasks(task_file)
    found = False
    if len(tasks)>0:
        for task in tasks:
            task_list = task.strip().split("|")
            if task_list[4] == "Pending":
                if not found:
                    print()
                    title()
                display_task(task_list)
                found = True
        if not found:
            print()
            print(f"{RED}Pending tasks not found ❌{RESET}")
    else:
        print()
        print(f"{RED}No Pendings to search ❌{RESET}")

def update_status(task_file):
    tasks = load_tasks(task_file)
    while True:
        pending_task = False
        found = False
        if len(tasks)>0:
            for task in range(len(tasks)):
                task_list = tasks[task].strip().split("|")
                if task_list[4]=="Pending":
                    pending_task = True
            if not pending_task:
                print()
                print("All Tasks are already completed 👌🏼")
                break
            view_tasks(task_file)
            task_id = get_task_id()
            if task_id == None:
                return
            for task in range(len(tasks)):
                task_list = tasks[task].strip().split("|")
                    
                if task_id == task_list[0]:
                    if task_list[8] == "Daily":
                        print()
                        print(f"{RED}Daily Tasks can only be updated from 'View Daily Tasks' ❌{RESET}")
                        return
                    found = True
                    if task_list[4] == "Completed":
                        print()
                        print("Already completed 👌🏼")
                    else:
                        task_list[4]="Completed"
                        task_list[7]=str(date.today().strftime("%d-%m-%Y"))
                        print()
                        title()
                        display_task(task_list)
                        print()
                        print(f"{GREEN}Task Marked Completed ✅{RESET}")
                        joinedTask = "|".join(task_list)
                        tasks[task] = joinedTask+"\n"
                        save_tasks(tasks,task_file)
                        break
            if found:
                break
            else:
                print()
                print(f"{RED}Task not found ❌{RESET}")
        else:
            print()
            print(f"{RED}No tasks to mark ❌{RESET}")
            break

def delete_task(task_file):
    tasks = load_tasks(task_file)
    while True:
        found = False
        if len(tasks)>0:
            view_tasks(task_file)
            task_id = get_task_id()
            if task_id == None:
                return
            for task in range (len(tasks)):
                task_list = tasks[task].strip().split("|")
                if task_id == task_list[0]:
                    print()
                    action = confirm_action()
                    if action == "Yes":
                        print()
                        print("Deleting Task : ")
                        print()
                        title()
                        display_task(task_list)
                        tasks.pop(task)
                        found = True
                        save_tasks(tasks,task_file)
                        print()
                        print(f"{GREEN}Task deleted successfully ✅{RESET}")
                    else:
                        print()
                        print(f"{RED}Delete cancelled ❌{RESET}")
                        return
                    break
            if found:
                break
            else:
                print()
                print(f"{RED}Task not found ❌{RESET}")
        else:
            print()
            print(f"{RED}No tasks to delete ❌{RESET}")
            break

def task_reset(task_file):
    tasks = load_tasks(task_file)
    today = str(date.today().strftime("%d-%m-%Y"))
    updated = False

    for task in range(len(tasks)):
        task_list = tasks[task].strip().split("|")
        if task_list[8] == "Daily":
            completed_days = task_list[9].split(",")
            if today not in completed_days:
                task_list[4] = "Pending"
                task_list[7] = "None"
                joined_task = "|".join(task_list)
                tasks[task] = joined_task + "\n"
                updated = True

    if updated:
        save_tasks(tasks, task_file)

def show_daily_tasks(task_file):
    tasks = load_tasks(task_file)
    found = False

    if len(tasks) > 0:
        for task in tasks:
            task_list = task.strip().split("|")
            created_date = datetime.strptime(task_list[5], "%d-%m-%Y").date()
            age = (date.today() - created_date).days
            if task_list[8] == "Daily":
                if task_list[9] == "None":
                    completed_days = 0
                else:
                    completed_days = len(task_list[9].split(","))
                if not found:
                    print()
                    print("=" * 70)
                    print(f"{'ID':<5}{'Category':<15}{'Priority':<10}{'Status':<12}{'Done':<8}{'Age':<10}{'Task'}")
                    print("=" * 70)
                found = True
                print(
                    f"{task_list[0]:<5}"
                    f"{task_list[2]:<15}"
                    f"{task_list[3]:<10}"
                    f"{task_list[4]:<12}"
                    f"{str(completed_days) + ' Days':<8}"
                    f"{str(age+1) + ' Days':<10}"
                    f"{task_list[1]}"
                    )        

        if not found:
            print()
            print(f"{RED}No Daily Tasks Found ❌{RESET}")
            return

        print()
        action = daily_task()
        if action == "Go back":
            return
        task_id = get_task_id()
        if task_id == None:
            return
        for task in range(len(tasks)):
            task_list = tasks[task].strip().split("|")
            if task_list[8] == "Daily" and task_list[0] == task_id:
                if task_list[4] == "Completed":
                    print()
                    print("Already completed 👌🏼")
                    return
                else:
                    task_list[4] = "Completed"
                    task_list[7] = str(date.today().strftime("%d-%m-%Y"))

                    if task_list[9] == "None":
                        task_list[9] = str(date.today().strftime("%d-%m-%Y"))
                    else:
                        task_list[9] += "," + str(date.today().strftime("%d-%m-%Y"))

                    tasks[task] = "|".join(task_list) + "\n"
                    save_tasks(tasks, task_file)
                    print()
                    print(f"{GREEN}Task Marked Completed ✅{RESET}")
                    return
        print()
        print(f"{RED}Task not found ❌{RESET}")
    else:
        print()
        print(f"{RED}No Daily Tasks Found ❌{RESET}")