import datetime

def display_welcome():
    print("--- 🚀 My GitHub Project Tracker ---")
    print(f"Current Date: {datetime.date.today()}")
    print("-----------------------------------")

def get_goals():
    goals = [
        "Learn how to create a repository ✅",
        "Push my first piece of code ⏳",
        "Master the 'git commit' command ⏳"
    ]
    return goals

def show_progress():
    display_welcome()
    print("Current Goals:")
    for goal in get_goals():
        print(f"- {goal}")
    print("\nKeep coding! Every commit counts.")

if __name__ == "__main__":
    show_progress()
