a= int(input("Nhap a: "))
b= int(input("Nhap b: "))
pheptoan= input("Nhap phep toan(+,-,*,/): ")

if pheptoan=='+':
    print(a+b)
elif pheptoan=='-':
    print(a-b)
elif pheptoan=='*':
    print(a*b)
elif pheptoan=='/':
    if b == 0:
      print("Không thể chia cho 0")
    else:
      print(a / b)
else:
    print("Phep toan khong hop le!")
