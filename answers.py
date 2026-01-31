import os

#question 1
print(os.getcwd())

#question 2
print(os.listdir())

#question 3
def print_folder_contents(path):
    current_path = os.getcwd()
    os.chdir(path)
    print(os.listdir())
    os.chdir(current_path)

#question 4
def print_files(path):
    files_list = os.listdir(path)
    for value in files_list:
        if os.path.isdir(os.path.join(path, value)):
            print_files(os.path.join(path, value))
        else:
            print(value)

#question 5
def return_py_files(path):
    py_files = []
    files_list = os.listdir(path)
    for value in files_list:
        if value.endswith(".py"):
           py_files.append(value)
        elif os.path.isdir(os.path.join(path, value)):
            return_py_files(os.path.join(path, value))
    return py_files

#question 6
def count_fil_per_extension(path):
    num_of_files = {}
    files_list = os.listdir(path)
    for value in files_list:
        split_file = os.path.splitext(os.path.join(path, value))
        end_file = split_file[1]
        if end_file in num_of_files:
            num_of_files[end_file] += 1
        else:
            num_of_files[end_file] = 1
    return num_of_files

#question 7
def return_larger_files(path, size:int):
    files_larger = []
    files_list = os.listdir(path)
    for value in files_list:
        value_size = os.path.getsize(os.path.join(path, value))
        if value_size > size:
            files_larger.append(os.path.join(path, value))
    return files_larger
