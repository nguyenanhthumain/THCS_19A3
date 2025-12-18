n = [1,2,3,4,5,6,7,8,9,10]
timmax = 0
timmax2 = 0
for i in range(len(n)):
    if(n[i] > timmax):
        timmax = n[i]
for i in range(len(n)):
    if(n[i] > timmax2 and n[i] < timmax):
        timmax2 = n[i]
print("Số lớn thứ hai trong danh sách là:", timmax2)