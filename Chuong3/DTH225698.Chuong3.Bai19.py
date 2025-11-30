x=int(input("Nhap x: "))
n=int(input("Nhap n: "))

s=x
tu=1
mau=1

for i in range(1,n):
    tu *=pow(x,2*i+1)
    mau *=(mau+1)*(mau+2)
    s += (tu/mau)
print("S(x,n)=",s)
