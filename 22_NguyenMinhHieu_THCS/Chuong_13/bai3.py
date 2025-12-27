inteeger_list = [3, 4, 2, 4, 6, 7, 8, 4, 2, 1, 9]

with open('so_nguyen.txt', 'w', encoding = 'utf-8') as file:
    for i in inteeger_list:
        file.writelines([str(i), "\n"])