from math import sqrt
n=int(input("Nhap n>0: "))
while (n<1):
    n=int(input("Nhap lai n>0: "))

Sum=float(2);
for i in range(1,n):
    Sum+=sqrt(2)
print("Tong bang: ",sqrt(Sum))