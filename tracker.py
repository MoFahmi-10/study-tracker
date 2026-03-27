print ("WELCOME TO DAILY STUDY TRACKER...")
sessions = {}

def add_session (sessions):
    try :
        session_count = int(input("how many sessions you want to enter?: "))
    except ValueError :
        print ("please enter a valid number.")
        return
    for i in range (session_count):
        subject = input (f"Enter sub. name for session No. {i+1}: ")
        try:
            hours = int(input (f"Enter  hours studied for {subject}: ") )
        except ValueError:
            print("invalid numbers, must be a number skipping the session.")
            continue
        sessions[subject] = hours
        print (f"added sessions : {subject} --- {hours} hours.")

def delete_session(sessions):
    subject_to_delete = input ("Enter the session name you want to delete: ")

    if subject_to_delete in sessions :
        del sessions[subject_to_delete]
        print (f"'{subject_to_delete}' has been deleted.")

    else :
        print ("this session doesn't exist in the sessions.")

def view_sessions(sessions):
    if sessions:
        print ("\n session list :")
        for subject, hours in sessions.items():
            print (f"{subject} --- {hours} hours")
    else :
        print("there's no sessions to view.")

def total_hours (sessions): 
    if sessions :
        total = sum(int(hours) for hours in sessions.values())
        print (f"\ntotal study hours: {total}")
        return total
    else:
        print ("no sessions to calculate total hours")
        return 0

while True :
    print ("\nstudy sessions manager..")
    print ("1- add session")
    print ("2- delete session")
    print ("3- view session")
    print ("4- total hours studied")
    print ("5- exit")

    choice = input("choose an option (1-5): ")

    try:
        if choice == "1":
            add_session(sessions)
        elif choice == "2":
            delete_session(sessions)
        elif choice == "3":
            view_sessions(sessions)
        elif choice == "4":
            total_hours(sessions)
        elif choice == "5":
            print ("exiting program... bye")
            break
        else :
            print ("invalid choice, enter 1-5.")

    except Exception as e :
        print (f"error occurred: {e}. try again.")
