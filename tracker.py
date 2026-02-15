import json
import os
from datetime import date

DATA_FILE = "goals.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_goal(goal_name):
    data = load_data()
    today = str(date.today())
    
    if today not in data:
        data[today] = []
    
    data[today].append({"goal": goal_name, "completed": False})
    save_data(data)
    print(f"Added: {goal_name}")

def list_goals():
    data = load_data()
    today = str(date.today())
    
    if today not in data or not data[today]:
        print("\nNo goals set for today yet!")
        return []
    
    print(f"\n--- Goals for {today} ---")
    for i, g in enumerate(data[today]):
        status = "✓" if g["completed"] else " "
        print(f"{i + 1}. [{status}] {g['goal']}")
    return data[today]

def complete_goal(index):
    data = load_data()
    today = str(date.today())
    
    if today in data and 0 <= index < len(data[today]):
        data[today][index]["completed"] = True
        save_data(data)
        print("Goal marked as complete!")
    else:
        print("Invalid goal number.")
