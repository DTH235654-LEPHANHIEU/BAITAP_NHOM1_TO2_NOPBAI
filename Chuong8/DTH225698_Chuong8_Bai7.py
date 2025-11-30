import tkinter as tk

def chuyen_nam():
    nam_duong = int(entry_nam_duong.get())
    nam_am = chuyen_nam_am_lich(nam_duong)
    label_kq_nam_am.config(text=nam_am)

def chuyen_nam_am_lich(nam_duong):
    can = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ","Canh", "Tân", "Nhâm", "Quý"]
    chi = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]
    return f"{can[(nam_duong - 4) % 10]} {chi[(nam_duong - 4) % 12]}"

window = tk.Tk()
window.title("Chuyển đổi năm")
window.configure(bg="yellow")

label_nam_duong = tk.Label(window, text="Nhập năm dương:", bg="yellow")
entry_nam_duong = tk.Entry(window)
button_chuyen = tk.Button(window, text="Chuyển", command=chuyen_nam, bg="blue", fg="white")
label_nam_am = tk.Label(window, text="Năm âm:", bg="yellow")
label_kq_nam_am= tk.Label(window, text="", bg="yellow")
label_nam_duong.grid(column=0,row=0,padx=5,pady=5,sticky="ew")
entry_nam_duong.grid(column=2,row=0,padx=5,pady=5,sticky="ew")
button_chuyen.grid(column=2,row=1,padx=5,pady=5,sticky="ew")
label_nam_am.grid(column=0,row=2,padx=5,pady=5,sticky="ew")
label_kq_nam_am.grid(column=2,row=2,padx=5,pady=5,sticky="ew")

window.mainloop()