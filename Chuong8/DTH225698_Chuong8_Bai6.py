import tkinter as tk

def create_button( text, style, borderwidth):
    button = tk.Button(root, text=text, relief=style, bd=borderwidth)
    button.grid(row=row, column=col,padx=5,pady=5, sticky="ew")


root = tk.Tk()
root.title("Các loại style của Button")
row=0
col=0
styles = ["raised", "sunken", "flat", "ridge", "groove", "solid"]

for i in range(5):

    label = tk.Label(root, text=f"borderwidth = {i}")
    label.grid(row=row, column=col,padx=5,pady=5, sticky="ew")

    col = 1

    for style in styles:
        create_button( style, style, i)
        col += 1
    row+=1
    col=0
root.mainloop()