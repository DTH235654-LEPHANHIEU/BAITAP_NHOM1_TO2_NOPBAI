lst = []
n = int(input("Nhập số phần tử: "))
so = float(input("Nhập phần tử: "))
lst.append(so)
for i in range(n-1):
    so = float(input("Nhập phần tử: "))
    while so > lst[i]:
        print("Nhập sai!")
        so = int(input("Vui lòng nhập lại: "))
    if so <= lst[i]:
        lst.append(so)
    
print(lst)

