lst = []
n = int(input("Nhập số phần tử: "))
sole = 0
sochan = 0
mangsole = []
mangsochan = []
snt = []
ksnt = []
def CheckSNT(so):
    if so <= 1:
        return False
    if so <= 3:
        return True
    if so % 2 == 0 or so % 3 == 0:
        return False
    i = 5
    while i * i <= so:
        if so % i == 0 or so % (i + 2) == 0:
            return False
        i += 6
    return True
    
for i in range(n):
    so = int(input("Nhập phần tử: "))
    lst.append(so)

for i in range(n):
    if lst[i]%2==0:
        sochan+=1
        mangsochan.append(lst[i])
    else:
        sole+=1
        mangsole.append(lst[i])

    if CheckSNT(lst[i]):
        snt.append(lst[i])
    else:
        ksnt.append(lst[i])

print("Xuất mảng: ", lst)
print("Số lẻ: ",sole)
print("Số chẵn: ", sochan)
print("Mảng số lẻ: ", mangsole)
print("Mảng số chẵn: ", mangsochan)
print("Các số nguyên tố", snt)
print("Các số không phải số nguyên tó: ", ksnt)