import tkinter as tk
from tkinter import messagebox

# Hàm chuyển đổi từ độ F sang độ C
def chuyen():
    try:
        fahrenheit = float(entry_f.get())  # Lấy giá trị nhập từ Entry
        celsius = (fahrenheit - 32) * 5/9  # Công thức chuyển đổi
        label_c_result.config(text=f"{celsius:.2f} °C")  # Hiển thị kết quả
    except ValueError:
        messagebox.showerror("Lỗi", "Vui lòng nhập một số hợp lệ!")

# Tạo cửa sổ giao diện
window = tk.Tk()
window.title("Chuyển đổi nhiệt độ")
window.configure(bg="yellow")


label_f = tk.Label(window, text="Nhập độ F", font=("Arial", 14), bg="yellow")
entry_f = tk.Entry(window, font=("Arial", 14), width=10)
button_chuyen = tk.Button(window, text="Chuyển", command=chuyen, bg="blue", fg="white")
label_c_text = tk.Label(window, text="Độ C:", font=("Arial", 14), bg="yellow")
label_c_result = tk.Label(window, text="", font=("Arial", 14), bg="yellow")
label_f.grid(column=0,row=0,padx=40,pady=5,sticky="ew")
entry_f.grid(column=5,row=0,padx=40,pady=5,sticky="ew")
button_chuyen.grid(column=5,row=1,padx=40,pady=5,columnspan=2)
label_c_text .grid(column=0,row=2,padx=40,pady=5,sticky="ew")
label_c_result.grid(column=5,row=2,padx=40,pady=5,sticky="ew")

# Chạy vòng lặp giao diện
window.mainloop()
