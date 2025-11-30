import tkinter as tk
from tkinter import messagebox

# Hàm xử lý sự kiện các nút bấm
def btn_click(item):
    global expression
    expression += str(item)
    string.set(expression)

def create_button(button_text):
    tk.Button(root, text=button_text, width=15, command=lambda x=button_text: btn_click(x)).grid(row=row, column=col,sticky="EW")
def btn_result():
    global expression
    try:
        result = str(eval(expression))  # Tính toán biểu thức
        string.set(result)
        expression = result
    except:
        string.set("Lỗi!")
        expression = ""
def btn_clear():
    global expression
    expression = ""
    string.set("")
# Khởi tạo ứng dụng Tkinter
root = tk.Tk()

root.title("Máy tính bỏ túi")

string = tk.StringVar()
expression = ""
input_show = tk.Entry(root, font=("Arial", 18), textvariable=string, width=25,bd=5, insertwidth=4, justify=tk.RIGHT)
input_show.grid(row=0, column=0, columnspan=3)

number = [
    '1','2','3',
    '4','5','6',
    '7','8','9',
    '-','0','.',
]
buttons = [
    '+','-','*','/'
]
row = 1
col = 0

for i in number:
    create_button(i)
    col += 1
    if col > 2:
        col = 0
        row += 1
for i in buttons:
    create_button(i)
    col += 1
    if col > 2:
        col = 0
        row += 1
tk.Button(root, text='=', width=15,command=btn_result).grid(row=row, column=col)
tk.Button(root, text="Clr", width=15, command=btn_clear).grid(row=row+1, column=0,columnspan=3,sticky='EW')
# Chạy ứng dụng
root.mainloop()
