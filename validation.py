from datetime import (datetime,date)
from getpass import getpass
from colors import RED,GREEN,BLUE,BOLD,YELLOW,RESET

def get_username():
    print()
    while True:
        name = input("Enter username or type 'back' to exit : ").strip().title()
        if "|" in name:
            print()
            print(f"{RED}Username cannot contain the '|' character ❌{RESET}")
            print()
        elif name:
            return name
        else:
            print()
            print(f"{RED}Invalid name. Enter Correct Name ❌{RESET}")
        
def get_password():
    print()
    while True:
        password = getpass("Enter your password ( Enter with 1 Upper, 1 Lower, 1 Digit and 1 Special Character ) : ")
        print()
        password_flag = False
        strength_flag = False
        uppercase = False
        lowercase = False
        digit = False
        specialcharacters = False
        
        if (len(password)>=8):
        
            for i in password:
                if i.isupper():
                    uppercase = True
                if i.islower():
                    lowercase = True
                if i.isdigit():
                    digit = True
                elif not i.isalnum():
                    specialcharacters = True
 
            if uppercase and lowercase and digit and specialcharacters:
                strength_flag = True
                re_pass = getpass("Confirm your password : ")
                if password == re_pass:
                    password_flag = True
                else:
                    print()
                    print(f"{RED}Passwords are not same ❌{RESET}")
                    print()
                    continue
            else:
                print(f"{RED}Weak password.Enter with 1 Upper character, 1 Lower character, 1 Digit, 1 Special Character.{RESET}")
                print()
                continue
            
            if password_flag and strength_flag:
                return password
                
        else:
            print(f"{RED}Enter more than 8 Characters.{RESET}")
            print()
            continue

def task_validation():
    while True:
        print()
        task_name = input("Enter Task Name or 'back' to exit: ").strip().title()
        if "|" in task_name:
            print()
            print(f"{RED}Task name cannot contain the '|' character ❌{RESET}")
        elif task_name.lower() == "back":
            return
        elif task_name:
            return task_name
        else:
            print()
            print(f"{RED}Invalid task. Enter Correct Task ❌{RESET}")
        
def date_validation():
    while True:
        print()
        start = input("Enter Start Date [ DD-MM-YYYY ] or type 'back' to exit: ")
        if start == "back":
            return None,None
        print()
        end = input("Enter End Date [ DD-MM-YYYY ] : ")
        try:
            start_date = datetime.strptime(start, "%d-%m-%Y").date()
            end_date = datetime.strptime(end, "%d-%m-%Y").date()
            if start_date > end_date:
                print()
                print(f"{RED}Start date can't be greater than End date ❌{RESET}")
                continue
            else:
                return start_date, end_date
        except ValueError:
            print()
            print(f"{RED}Enter Date in Correct Format [ DD-MM-YYYY ] ❌{RESET}")

def due_date():
    while True:
        print()
        start = input("Enter Due Date [ DD-MM-YYYY ] : ")
        try:
            entered_date = datetime.strptime(start, "%d-%m-%Y").date()
            if entered_date < date.today():
                print()
                print(f"{RED}Due Date can't be lesser than Today's Date ❌{RESET}")
                continue
            else:
                return entered_date
        except ValueError:
            print()
            print(f"{RED}Enter Date in Correct Format [ DD-MM-YYYY ] ❌{RESET}")

def get_task_id():
    while True:
        print()
        task_id = input("Enter Task Id or type 'back' to exit : ")
        if task_id == "back":
            return
        if (task_id == "") or (not task_id.isdigit()) or (int(task_id) <= 0):
            print()
            print(f"{RED}Invalid Input ❌{RESET}")
            continue
        else:
            return str(int(task_id))

def login_user_password():
    while True:
        print()
        exist_password = getpass("Enter your password : ")
        if exist_password.strip():
            return exist_password
        else:
            print()
            print(f"{RED}Invalid password ❌{RESET}")