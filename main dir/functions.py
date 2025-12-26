FILEPATH = "todo.txt"

def get_todos(filepath= FILEPATH):
    """ Read the text of a file and return the todos in a list
    """
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local

def write_todos(todos_arg, filepath=FILEPATH):
    """ Write the list of todos to a file
    """
    with open(filepath, "w") as file_local:
        file_local.writelines(todos_arg)


if __name__ == "__main__":
    print(get_todos())