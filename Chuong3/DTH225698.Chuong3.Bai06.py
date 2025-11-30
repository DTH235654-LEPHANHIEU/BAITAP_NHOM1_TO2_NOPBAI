def doc_so(n):
   
    don_vi = ["", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
    don_vi2 = ["", "một", "hai", "ba", "bốn", "lăm", "sáu", "bảy", "tám", "chín"]
    chuc = ["", "mười", "hai mươi", "ba mươi", "bốn mươi", "năm mươi", "sáu mươi", "bảy mươi", "tám mươi", "chín mươi"]
    if n < 10:
        return don_vi[n]
    else:
        return chuc[n // 10] + " " + don_vi2[n % 10]
n=int(input("Nhap n co 2 chu so: "))
while (n<1 or n>99):
    n=input("Nhap lai n: ")

print(doc_so(n))