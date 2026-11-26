
# My Python Toolkit

# Tool 1: Simple Calculator
# Performs basic mathematical calculations.
def calculator():
    print("\n--- Simple Calculator ---")

    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Cannot divide by zero!")
                return
            result = num1 / num2
        else:
            print("Invalid operator!")
            return

        print(f"The answer is: {result}")

    except ValueError:
        print("Please enter valid numbers.")


# Tool 2: To-Do List
# Allows users to add, view and remove tasks.
def todo_list():
    tasks = []

    while True:
        print("\n--- To-Do List ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Remove task")
        print("4. Back to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task added: {task}")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your task list is empty.")
            else:
                print("Your tasks:")
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("No tasks to remove.")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")

                try:
                    number = int(input("Enter task number to remove: "))
                    if 1 <= number <= len(tasks):
                        removed = tasks.pop(number - 1)
                        print(f"Removed: {removed}")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")


# Tool 3: Even or Odd Checker
# Checks whether a number is even or odd.
def even_odd_checker():
    print("\n--- Even or Odd Checker ---")

    try:
        number = int(input("Enter a whole number: "))

        if number % 2 == 0:
            print(f"{number} is an even number.")
        else:
            print(f"{number} is an odd number.")

    except ValueError:
        print("Please enter a valid whole number.")


# Main menu: Repeats until the user chooses Quit.
def main():
    print("Welcome to My Python Toolkit!")

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Simple Calculator")
        print("2. To-Do List")
        print("3. Even or Odd Checker")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            calculator()

        elif choice == "2":
            todo_list()

        elif choice == "3":
            even_odd_checker()

        elif choice == "4":
            print("Thank you for using My Python Toolkit. Goodbye!")
            break

        else:
            print(f"Sorry, {choice} is not a valid choice. Please try again.")


main()
