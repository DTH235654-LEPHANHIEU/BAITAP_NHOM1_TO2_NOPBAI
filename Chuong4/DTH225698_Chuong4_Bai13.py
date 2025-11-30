def SHT(n):
    tong = 0
    for i in range (1,int(n/2)+1,1):
        if(n%i==0):
            tong +=i
    if(tong==n):
        print("Đây là số hoàn hảo")
    else:
        print("Đây không phải là số hoàn hảo") 

def STV(n):
    tong = 0
    for i in range (1,n,1):
        if(n%i==0):
            tong +=i
    if(tong>n):
        print("Đây là số thịnh vượng")
    else:
        print("Đây không phải là số thịnh vượng")
n = int(input("Nhap n: "))
SHT(n)
STV(n)