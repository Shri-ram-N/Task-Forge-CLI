from pathlib import Path

def load_tasks(task_file):
    try:
        with open(task_file,"r") as open_tasks:
            task_read = open_tasks.readlines()
        return task_read
    except FileNotFoundError:
        with open(task_file,"a+"):
            pass
        return []
    
def save_tasks(tasks,task_file):
    with open(task_file,"w") as open_tasks:
        open_tasks.writelines(tasks)

def save_report(report,username,start_date,end_date):
    user_folder = Path("reports")/username
    user_folder.mkdir(parents=True,exist_ok=True)
    filename = f"{start_date}_to_{end_date}.txt"
    file_path = user_folder/filename
    with open(file_path,"w") as report_saving:
        report_saving.write(report)