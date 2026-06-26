tasks=[]
def main():
    
  massage="""
1.add task to tasks
2.mark task complete
3.view tasks
4.quit
"""
  while True:
    print(massage)
    choice=input("enter your choice:")
    if choice=="1":
        add_task()
    elif choice=="2":
        mark_task_complete()
    elif choice=="3":
        view_tasks()
    elif choice=="4":
        break
    else:
        print("invalid choice")
        
def add_task():
    task=input("Enter task:")
    task_info={"task":task ,"completed":False}
    tasks.append(task_info)
    print("task added to list successfuly")
def mark_task_complete():
    incomplete_task=[ task for task in tasks if task["completed"]==False]
    if not incomplete_task:
        print("No task to mark as complete")
        return
    for i,task in enumerate(incomplete_task):
         print(f"{i+1}- {task['task']}")
         print("-"*30)
    try:
     task_number=int(input("chooes a task number:"))
     incomplete_task[task_number-1]["completed"]=True
     print("task marked completed")
    except ValueError:
        print("Invalid error ,please enter a number")
    except IndexError:
        print("The number out of range,please enter a number in list")
def view_tasks():
    if not tasks:
        print("No tasks to view")
        return
    for i,task in enumerate(tasks):
        if task["completed"]==True:
            states="✔"
        else:
            states="❌"
        print(f"{i+1}. {task['task']} {states}")
main()