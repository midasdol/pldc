import os 
cwd = os.getcwd() 
print("Current working directory:", cwd)

os.chdir('../') # change current directory
cwd = os.getcwd() 
print("Current working directory:", cwd)

directory = "PythonUDU"
parent_dir = "D:/PTIT/"
path = os.path.join(parent_dir, directory)
 
os.mkdir(path)
print("Directory '% s' created" % directory)

path = "/"
dir_list = os.listdir(path) 
print("Files and directories in '", path, "' :") 
print(dir_list) 

file_name = "hello.txt"
is_file = os.path.exists(file_name) # check if a file exists
 
print(result)
