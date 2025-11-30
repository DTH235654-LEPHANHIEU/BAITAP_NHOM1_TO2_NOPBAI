import math
a=float(input("Nhap a>1: "))
while(a<0):
    a=float(input("a<=1. Vui long nhap lai a > 1): "))
x=float(input("Nhap x>0: "))
while(x<0):
    x=float(input("x<=0. Vui long nhap lai x > 0): "))

logax= math.log(x)/math.log(a)
print(f"log_{a}({x}) =",logax) 