from tracker import add_goal, list_goals, complete_goal

def menu():
    while True:
        print("\n--- DAILY GOAL TRACKER ---")
        print("1. View Today's Goals")
        print("2. Add New Goal")
        print("3. Mark Goal as Complete")
        print("4. Exit")
        
        choice = input("\nChoose an option: ")
        
        if choice == '1':
            list_goals()
        elif choice == '2':
            name = input("Enter your goal: ")
            add_goal(name)
        elif choice == '3':
            goals = list_goals()
            if goals:
                idx = int(input("Enter the goal number to complete: ")) - 1
                complete_goal(idx)
        elif choice == '4':
            print("Keep up the grind! Goodbye.")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    menu()
