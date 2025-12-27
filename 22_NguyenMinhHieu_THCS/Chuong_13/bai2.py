with open('vanban.txt', 'r', encoding = 'utf-8') as file:
    content = file.read()
    print(content)
    content = content.lower()
    words_list = content.split()

tu_dien = {}

for i in words_list:
    if(i in tu_dien):
        tu_dien[i] += 1
    else:
        tu_dien[i] = 1

for tu in tu_dien:
    print(f"{tu} : {tu_dien[tu]}")