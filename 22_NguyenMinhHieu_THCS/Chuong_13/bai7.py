import os

folders = ['my_project/src', 'my_project/docs', 'my_project/data']
for folder in folders:
    os.makedirs(folder, exist_ok = True)

files = [
    'my_project/src/main.py',
    'my_project/docs/README.md',
    'my_project/data/input.txt'
]

for i in files:
    with open(i, 'w') as file:
        pass
    
print("Cấu trúc thư mục 'my_project':")
for i, j, k in os.walk('my_project'):
    lv = i.replace('my_project', '').count(os.sep)
    indent = " " * 4 * lv
    print(f"{indent}{os.path.basename(i)}/")
    sub_indent = " " * 4 * (lv + 1)
    for f in k:
        print(f"{sub_indent}{f}")