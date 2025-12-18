n = input()
chu = 0
so = 0
db = 0
for i in n:
    if(i.isalpha()): # Chữ cái
        chu += 1
    elif(i.isdigit()): # Chữ số
        so += 1
    else: # Ký tự đặc biệt
        db += 1
print("Chữ cái:", chu)
print("Chữ số:", so)
print("Ký tự đặc biệt:", db)