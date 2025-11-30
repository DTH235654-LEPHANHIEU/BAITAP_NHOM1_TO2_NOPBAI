def BMI(height,weight):
    return weight/(height**2)
def PhanLoai(bmi):
    if bmi<18.5:
        return "Gầy"
    elif bmi<=24.9:
        return "Bình thường"
    elif bmi<=29.9:
        return "Hơi Béo"
    elif bmi<=34.9:
        return "Béo Phì Cấp Độ 1"
    elif bmi<=39.9:
        return "Béo Phì Cấp Độ 2"
    else:
        return "Béo Phì Cấp độ 3"
def NguyCoBenh(bmi):
    if bmi<18.5:
        return "Thấp"
    elif bmi<=24.9:
        return "Trung Bình"
    elif bmi<=29.9:
        return "Cao"
    elif bmi<=34.9:
        return "Cao"
    elif bmi<=39.9:
        return "Rất cao"
    else:
        return "Nguy Hiểm"

height=float(input("Nhập vào chiều cao:"))
weight=float(input("Nhập vào cân nặng:"))
bmi=BMI(height,weight)
print("BMI của bạn =",bmi)
print("Phân loại bạn =",PhanLoai(bmi))
print("Nguy cơ bệnh =",NguyCoBenh(bmi))