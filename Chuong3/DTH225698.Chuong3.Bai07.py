import datetime

def nextday(ngay, thang, nam):
    try:
        today= datetime.date(nam,thang,ngay)
        nextday= today + datetime.timedelta(days=1) 
        return nextday
    except ValueError:
        print("Ngay khong hop le. Vui long nhap lai!")
        return None

ngay = int(input("Nhập ngày: "))
thang = int(input("Nhập tháng: "))
nam = int(input("Nhập năm: "))

print("Ngay ke tiep: ", nextday(ngay, thang, nam))