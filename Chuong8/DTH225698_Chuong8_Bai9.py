import tkinter as tk
from tkinter import messagebox

# Hàm tính toán chỉ số BMI
def calculate_bmi():
    try:
        height = float(entry_height.get())  # Lấy chiều cao
        weight = float(entry_weight.get())  # Lấy cân nặng
        bmi = weight / (height ** 2)  # Công thức tính BMI
        entry_bmi_result.delete(0, tk.END)  # Xóa nội dung cũ
        entry_bmi_result.insert(0, f"{bmi:.2f}")  # Hiển thị chỉ số BMI

        # Xác định tình trạng cân nặng và nguy cơ phát triển bệnh
        if bmi < 18.5:
            status = "Gầy"
            risk = "Thấp"
        elif 18.5 <= bmi <= 24.9:
            status = "Bình thường"
            risk = "Thấp"
        elif 25 <= bmi <= 29.9:
            status = "Hơi béo"
            risk = "Hơi cao"
        else:
            status = "Béo phì"
            risk = "Cao"

        entry_status_result.delete(0, tk.END)  # Xóa nội dung cũ
        entry_status_result.insert(0, status)  # Hiển thị tình trạng cân nặng

        entry_risk_result.delete(0, tk.END)  # Xóa nội dung cũ
        entry_risk_result.insert(0, risk)  # Hiển thị nguy cơ phát triển bệnh
    except ValueError:
        messagebox.showerror("Lỗi", "Vui lòng nhập đúng định dạng số!")

# Tạo cửa sổ giao diện
window = tk.Tk()
window.title("Tính chỉ số BMI")
window.configure(bg="yellow")

# Nhập chiều cao
label_height = tk.Label(window, text="Nhập chiều cao (m):", bg="yellow")
label_height.grid(column=0, row=0, padx=10, pady=5, sticky="w")
entry_height = tk.Entry(window, width=15)
entry_height.grid(column=1, row=0, padx=10, pady=5, sticky="w")

# Nhập cân nặng
label_weight = tk.Label(window, text="Nhập cân nặng (kg):", bg="yellow")
label_weight.grid(column=0, row=1, padx=10, pady=5, sticky="w")
entry_weight = tk.Entry(window, width=15)
entry_weight.grid(column=1, row=1, padx=10, pady=5, sticky="w")

# Nút tính BMI
btn_calculate = tk.Button(window, text="Tính BMI", command=calculate_bmi, bg="blue", fg="white")
btn_calculate.grid(column=1, row=2, padx=10, pady=10, sticky="w")

# Kết quả BMI
label_bmi_text = tk.Label(window, text="BMI của bạn:", bg="yellow")
label_bmi_text.grid(column=0, row=3, padx=10, pady=5, sticky="w")
entry_bmi_result = tk.Entry(window, width=15)
entry_bmi_result.grid(column=1, row=3, padx=10, pady=5, sticky="w")

# Tình trạng cân nặng
label_status_text = tk.Label(window, text="Tình trạng của bạn:", bg="yellow")
label_status_text.grid(column=0, row=4, padx=10, pady=5, sticky="w")
entry_status_result = tk.Entry(window, width=15)
entry_status_result.grid(column=1, row=4, padx=10, pady=5, sticky="w")

# Nguy cơ phát triển bệnh
label_risk_text = tk.Label(window, text="Nguy cơ phát triển bệnh:", bg="yellow")
label_risk_text.grid(column=0, row=5, padx=10, pady=5, sticky="w")
entry_risk_result = tk.Entry(window, width=15)
entry_risk_result.grid(column=1, row=5, padx=10, pady=5, sticky="w")

# Nút thoát
btn_exit = tk.Button(window, text="Thoát", command=window.quit, bg="red", fg="white")
btn_exit.grid(column=1, row=6, padx=10, pady=10, sticky="w")

# Chạy vòng lặp giao diện
window.mainloop()
