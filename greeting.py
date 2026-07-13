from datetime import datetime

def greet_aditya():
    current_hour = datetime.now().hour
    name = "Aditya"

    if 5 <= current_hour < 12:
        greeting = f"Good Morning, {name}! 🌅"
    elif 12 <= current_hour < 17:
        greeting = f"Good Afternoon, {name}! ☀️"
    elif 17 <= current_hour < 21:
        greeting = f"Good Evening, {name}! 🌆"
    else:
        greeting = f"Good Night, {name}! 🌙"

    print(greeting)

if __name__ == "__main__":
    greet_aditya()
