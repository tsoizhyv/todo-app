from functions import get_todos, write_todos
import time


now = time.strftime("Today is %b %d %Y %H:%M:%S")
print(now)
while True:
    user_prompt = input("Type add, show, edit, complete for completed tasks or exit to quit: ")
    user_prompt = user_prompt.lower()
    user_prompt = user_prompt.strip()

    if user_prompt.startswith("add"):
        if len(user_prompt)> 4 :
            todo= user_prompt[4:] +"\n"
            todo= todo.title()
        else:
            todo= input("Enter todo:") + "\n"

        todos= get_todos()

        todos.append(todo)

        write_todos(todos)

    elif user_prompt.startswith("show"):
        todos= get_todos()

        # new_todos = [item.strip("\n") for item in todos]

        for index, item in enumerate(todos):
            item = item.strip("\n")
            index = index + 1
            row = f"{index}: {item}"
            print(row)
    elif user_prompt.startswith("edit"):
        try:
            todos= get_todos()

            number = int(user_prompt[5:])
            number -= 1
            new_todo = input("Enter new todo:")
            todos[number] = new_todo + "\n"
            write_todos(todos)

        except ValueError:
            print("Invalid input. Please enter number of task.")
            continue
    elif user_prompt.startswith("complete"):
        try:
            todos= get_todos()
            comptask= int(user_prompt[9:])
            comptask -=1

            todo_to_remove = todos[comptask].strip("\n")
            todos.pop(comptask)
            write_todos(todos)
            
        except ValueError:
            print("Invalid input. Please enter number of task.")
            continue

        print(f"Todo {todo_to_remove} has been removed.")
    elif user_prompt.startswith("exit"):
        break
    else:
        print("Invalid input. Please try again.")

print("Bye!")