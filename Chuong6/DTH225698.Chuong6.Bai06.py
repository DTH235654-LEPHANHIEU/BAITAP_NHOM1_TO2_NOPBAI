from random import randrange
lst = []
n = int(input("Nhập số phần tử ngẫu nhiên: "))

for i in range(n):
    so = randrange(0,100)
    if so not in lst:
        lst.append(so)
    else:
        print("List có số trùng nhau!")

print("Danh sách các số:", lst)