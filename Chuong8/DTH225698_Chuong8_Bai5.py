
import tkinter as tk
from tkinter import messagebox, Button


def login():
    username = username_entry.get()
    password = password_entry.get()
    if username == "admin" and password == "password":  # Đây chỉ là kiểm tra cơ bản
        messagebox.showinfo("Login Successful", "Welcome!")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")
def forget():
    def change_password():
        old_password = old_pass.get()
        new_password = new_pass.get()
        confirm_password = confirm_pass.get()

        if not old_password or not new_password or not confirm_password:
            messagebox.showwarning("Cảnh báo", "Vui lòng điền đầy đủ các trường!")
        elif new_password != confirm_password:
            messagebox.showerror("Lỗi", "Mật khẩu mới không trùng khớp!")
        else:
            # Đây là nơi bạn có thể kiểm tra mật khẩu cũ và lưu mật khẩu mới
            # Ví dụ: kiểm tra old_password == "mật khẩu cũ"
            messagebox.showinfo("Thành công", "Mật khẩu đã được thay đổi thành công!")
            old_pass.set("")
            new_pass.set("")
            confirm_pass.set("")
            replace_window.destroy()

    # Khởi tạo ứng dụng
    replace_window = tk.Tk()
    replace_window.title("Đổi mật khẩu")
    replace_window.geometry("400x200")
    replace_window.resizable(False, False)

    # Biến lưu mật khẩu
    old_pass = tk.StringVar()
    new_pass = tk.StringVar()
    confirm_pass = tk.StringVar()

    # Giao diện màn hình
    tk.Label(replace_window, text="Enter New Password", font=("Arial", 14, "bold"), fg="blue").grid(row=0, column=0, columnspan=2, pady=10)

    tk.Label(replace_window, text="Old Password:").grid(row=1, column=0, padx=10, pady=5, sticky="E")
    old_pass=tk.Entry(replace_window, show="*", width=25)
    old_pass.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(replace_window, text="New Password:").grid(row=2, column=0, padx=10, pady=5, sticky="E")
    new_pass=tk.Entry(replace_window, show="*", width=25)
    new_pass.grid(row=2, column=1, padx=10, pady=5)

    tk.Label(replace_window, text="Enter New Password Again:").grid(row=3, column=0, padx=10, pady=5, sticky="E")
    confirm_pass=tk.Entry(replace_window, show="*", width=25)
    confirm_pass.grid(row=3, column=1, padx=10, pady=5)

    # Nút OK và Cancel
    Button(replace_window, text="OK", command=change_password, width=10, bg="lightgreen").grid(row=4, column=0, padx=10, pady=10,sticky="E")
    Button(replace_window, text="Cancel", command=replace_window.quit, width=10, bg="red").grid(row=4, column=1, padx=10, pady=10, sticky="W")

    # Chạy ứng dụng
    replace_window.mainloop()


# Tạo cửa sổ chính
root = tk.Tk()
root.title("Login Screen")
root.geometry("250x150")

# Nhãn cho tên đăng nhập
username_label = tk.Label(root, text="Username: ")
username_label.grid(column = 0,row=0,sticky='EW')
# Ô nhập tên đăng nhập
username_entry = tk.Entry(root)
username_entry.grid(column = 1,row=0,sticky='EW')

# Nhãn cho mật khẩu
password_label = tk.Label(root, text="Password: ")
password_label.grid(column = 0,row=1,sticky='EW')
# Ô nhập mật khẩu
password_entry = tk.Entry(root, show="*")
password_entry.grid(column = 1,row=1,sticky='EW')

forget_btn=tk.Button(root,text='Đổi mật khẩu',command=forget,bd=0)
forget_btn.grid(column = 1,row=2,sticky='EW')
# Nút đăng nhập
login_button = tk.Button(root, text="Login", command=login)
login_button.grid(column = 0,row=3,columnspan=3,sticky='EW')

# Chạy vòng lặp giao diện
root.mainloop()
