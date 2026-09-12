from file_handler import load_tasks
from task_manager import task_reset
from datetime import datetime, date
from colors import BOLD,YELLOW,RESET

def calculate_summary(username,task_file):
    task_reset(task_file)
    today_pending = []
    hour = datetime.now().hour
    total = 0
    completed = 0
    pending = 0
    high = 0
    medium = 0
    low = 0
    today_due = 0
    completed_late = 0
    overdue = 0
    daily_total = 0
    daily_completed = 0
    daily_pending = 0
    
    tasks_data = load_tasks(task_file)
    today = date.today()
    today_date = datetime.strftime(today,"%d-%m-%Y")
    for task in tasks_data:
        total+=1
        task_list = task.strip().split("|")
        if task_list[6] != "None":
            due_date = datetime.strptime(task_list[6], "%d-%m-%Y").date()
        else:
            due_date = None

        if task_list[8] == "Daily":
            daily_total += 1
            if task_list[4] == "Completed":
                daily_completed += 1
            elif task_list[4] == "Pending":
                daily_pending += 1

        if task_list[7] != "None":
            completed_date = datetime.strptime(task_list[7], "%d-%m-%Y").date()
        
        if task_list[3] == "High":
            high+=1
        elif task_list[3] == "Medium":
            medium+=1
        elif task_list[3] == "Low":
            low+=1

        if task_list[4] == "Completed":
            completed+=1
        elif task_list[4] == "Pending":
            pending+=1

        if due_date == today and task_list[4] == "Pending":
            today_due += 1

        if task_list[8] == "Daily" and task_list[4] == "Pending":
            today_pending.append(task_list[1])

        if task_list[7] != "None" and due_date is not None:
            if completed_date > due_date and task_list[4] == "Completed":
                completed_late+=1

        if due_date is not None and due_date < today and task_list[4] == "Pending":
            overdue+=1

    if total>0:
        completion = round((completed/total)*100,1)
    else:
        completion = 0
    filled = int(completion//10)
    progress_bar = "█" * filled + "░" * (10 - filled)

    if completion == 100:
        message = "🏆 Congratulations! All tasks completed."
    elif completion >= 70:
        message = "🔥 Great work! You're almost there."
    elif completion >= 30:
        message = "🚀 Nice progress! Keep going."
    else:
        message = "🌱 Every task completed is a step forward."

    if daily_total > 0:
        daily_completion = round((daily_completed / daily_total) * 100, 1)
    else:
        daily_completion = 0

    if daily_pending == 0:
        daily_message = "🎉 Excellent! All Daily Tasks Completed."

    elif daily_pending == 1:
        daily_message = "💪 Just one Daily Task left."

    elif daily_pending <= 3:
        daily_message = "🚀 You're almost there. Keep Going."

    else:
        daily_message = "🔥 Stay Focused! Finish your Daily Tasks."

    if hour < 12:
        greet = "Good Morning 🌄, good to see you..."
    elif hour < 17:
        greet = "Good Afternoon 🌞, good to see you..."
    else:
        greet = "Good Evening 🌥️, good to see you..."
      
    return {
    "username":username,
    "total": total,
    "completed": completed,
    "pending": pending,
    "high": high,
    "medium": medium,
    "low": low,
    "today": today_date,
    "today_pending": today_pending,
    "today_due": today_due,
    "completed_late": completed_late,
    "overdue": overdue,
    "daily_total": daily_total,
    "daily_completed": daily_completed,
    "daily_pending": daily_pending,
    "daily_completion": daily_completion,
    "daily_message": daily_message,
    "completion": completion,
    "progress_bar": progress_bar,
    "message": message,
    "greet" : greet
}

def show_summary(summary):

    pending_tasks = ""
    if len(summary["today_pending"]) > 0:
        count = 1
        for task in summary["today_pending"]:
            pending_tasks += f"                             {count}. {task}\n\n"
            count += 1
    else:
        pending_tasks = "                        🎉 No Pending Tasks For Today!\n"

    format_report = f"""
═════════════════════════════════════════════════════════════════════════════════

                           {BOLD}🚀 TASK FORGE DASHBOARD{RESET}

═════════════════════════════════════════════════════════════════════════════════

            {YELLOW}Welcome, {summary["username"]} !...{RESET} 

            {summary["greet"]}

            📅 Today           : {summary["today"]}

─────────────────────────────────────────────────────────────────────────────────

                        📋 Total Tasks     : {summary["total"]} 

                        ✅ Completed       : {summary["completed"]}

                        ⏳ Pending         : {summary["pending"]} 

─────────────────────────────────────────────────────────────────────────────────

                        🔥 High Priority   : {summary["high"]} 

                        🟡 Medium Priority : {summary["medium"]}

                        🟢 Low Priority    : {summary["low"]}

─────────────────────────────────────────────────────────────────────────────────

                        📅 Due Today       : {summary["today_due"]}

                        ⚠️ Overdue         : {summary["overdue"]}

                        ⌛ Completed Late  : {summary["completed_late"]}

─────────────────────────────────────────────────────────────────────────────────

                        📋 TODAY'S PENDING TASKS

{pending_tasks}
─────────────────────────────────────────────────────────────────────────────────

                        📋 DAILY TASK SUMMARY

                        Total Daily Tasks : {summary["daily_total"]}
    
                        Completed         : {summary["daily_completed"]}
    
                        Pending           : {summary["daily_pending"]}
    
                        Completion        : {summary["daily_completion"]}%

                {summary["daily_message"]}

─────────────────────────────────────────────────────────────────────────────────

                            📈 Progress

                            {summary["progress_bar"]} {summary["completion"]}{"%"} 

                {summary["message"]}

═════════════════════════════════════════════════════════════════════════════════
"""
    print(format_report)