import os
if not os.path.exists("Chuong 13/my_project"):
    os.mkdir("Chuong 13/my_project")
if not os.path.exists("Chuong 13/my_project/src"):
    os.mkdir("Chuong 13/my_project/src")
folder_path = "Chuong 13/my_project/src"
file_path = folder_path + "/main.py"
with open(file_path, "w") as f:
    f.write("")
print("['my_project]'")
print(os.listdir("Chuong 13/my_project"))
print(os.listdir("Chuong 13/my_project/src"))