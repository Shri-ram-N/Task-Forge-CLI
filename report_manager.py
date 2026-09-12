from datetime import datetime
from validation import date_validation
from colors import RED,RESET
from file_handler import load_tasks,save_report

def generate_report(task_file,username):
    tasks = load_tasks(task_file)
    if len(tasks)>0:
        start_date,end_date = date_validation()
        if start_date == None:
            return
        total = 0
        completed = 0
        pending = 0
        task_details = ""

        for task in tasks:
            task_list = task.strip().split("|")
            task_date = datetime.strptime(task_list[5], "%d-%m-%Y").date()
            if start_date <= task_date and  end_date >= task_date :
                total+=1
                if task_list[4] == "Completed":
                    completed +=1
                elif task_list[4] == "Pending":
                    pending +=1
                format_task = f"""
                  {"-"*30}
                      Task : {task_list[1]}
                      Priority : {task_list[3]}
                  {"-"*30}
"""
                task_details += format_task

        if total == 0:
            print()
            print(f"{RED}No tasks found in this date range ❌{RESET}")
        else:
            print()
            print("-"*60)
            print("Report generated successfully.")
            print()
            print(f"Location: reports/{username}/{start_date}_to_{end_date}.txt")
            print("-"*60)
            print()
            print()
            
            report = (f"""{"="*70} 

                        TASK FORGE REPORT
                       {"="*19}

               Date Range : {start_date} to {end_date}

                            SUMMARY
                           {"-"*9}   

                         Total Tasks : {total}
                         Completed   : {completed}
                         Pending     : {pending}

                          TASK DETAILS
                         {"-"*14}   
                    {task_details}
{"="*70}
""")
            save_report(report,username,start_date,end_date)
            print()
            print(report)
    else:
        print()
        print(f"{RED}No tasks to show ❌{RESET}")
        