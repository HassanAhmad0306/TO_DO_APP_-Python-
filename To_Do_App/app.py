def UniqueId():
    Id=0
    found=False
    with open("Tasks.txt",'r') as f:
        for line in f:
            parts=line.strip().split(',')
            if parts==2:
                continue
            tid,_=parts
            Id=int(tid)+1 
            found=True
        if found:
            return Id
    return Id+1
def ToDoApp():
    print("-------------- Welcome to To Do App --------------")
    totalTasks=int(input("Enter how many tasks you want to add? "))
    for i in range(1,totalTasks+1):
        taskName=input(f"Enter Task {i}: ")
        with open("Tasks.txt",'a') as f:
            f.write(f"{UniqueId()},{taskName}\n")
    with open("Tasks.txt",'r') as f:
        print(f"Today's tasks are")
        for line in f:
            parts=line.strip().split(',')
            if (parts==2):
                continue
            tid,tname=parts
            print(f"{tid} => {tname}")
    while True:
        op=int(input("1) Add Task.\n2) Update Task.\n3) Delete Task.\n4) View all Tasks.\n5) Exit.\n"))
        if op==1:
            add=input("Enter Task you want to add: ")
            with open("Tasks.txt",'a') as f:
                f.write(f"{UniqueId()},{add}\n")
                print(f"Task '{add}' has been added successfully...")
        elif op==2:
            with open("Tasks.txt",'r') as f:
                print(f"Total tasks are")
                for line in f:
                    parts=line.strip().split(',')
                    if (parts==2):
                        continue
                    tid,tname=parts
                    print(f"TaskID => {tid},Task name:  {tname}")
            taskID=input("Enter Task ID you want to Update: ")
            updTask=input("Enter Task you want to Add: ")
            updatedTasks=[]
            with open("Tasks.txt",'r') as f:
                lines=f.readlines()
                for line in lines:
                    parts=line.strip().split(',')
                    if (parts==2):
                        continue
                    tid,tname=parts
                    if taskID==tid:
                        updatedTasks.append(f"{taskID},{updTask}\n")
                        continue
                    updatedTasks.append(line)
            with open("Tasks.txt",'w') as f:
                f.writelines(updatedTasks)
                print(f"Task {taskID} ({tname}) has been Updated successfully...")
        elif op==3:
            with open("Tasks.txt",'r') as f:
                print(f"Total tasks are")
                for line in f:
                    parts=line.strip().split(',')
                    if (parts==2):
                        continue
                    tid,tname=parts
                    print(f"TaskID => {tid},Task name:  {tname}")
            delTaskID=input("Enter Task Id you want to delete: ")
            updatedTasks=[]
            with open("Tasks.txt",'r') as f:
                lines=f.readlines()
                for line in lines:
                    parts=line.strip().split(',')
                    if (parts==2):
                        continue
                    tid,tname=parts
                    if delTaskID==tid:
                        print(f"Task {delTaskID} ({tname}) has been deleted successfully...")
                        continue
                    updatedTasks.append(line)
            with open("Tasks.txt",'w') as f:
                f.writelines(updatedTasks)
        elif op==4:
            with open("Tasks.txt",'r') as f:
                print(f"Total tasks are")
                for line in f:
                    # parts=line.strip().split(',')
                    # if (parts==2):
                    #     continue
                    # tid,tname=parts
                    tid,tname=line.strip().split(',')
                    print(f"TaskID => {tid} , Task name:  {tname}")

        elif op==5:
            print("Exit the program..")
            break
        else:
            print("Invalid Input")
            print("Please enter a valid number from 1-5")
ToDoApp()