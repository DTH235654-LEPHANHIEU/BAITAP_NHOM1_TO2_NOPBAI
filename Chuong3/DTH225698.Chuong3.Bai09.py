thang=int(input("Nhap vao mo thang: "))
while(thang < 1 or thang>12):
    thang=int(input("Thang khong hop le! Nhap lai thang: "))
if(thang<=3):
    print(thang,"thuoc quy 1")
elif(thang<=6):
    print(thang,"thuoc quy 2")
elif(thang<=9):
    print(thang,"thuoc quy 3")
else:
    print(thang,"thuoc quy 4")