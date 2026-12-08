import tkinter as tk

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(0, result)
    except:
        clear()
        entry.insert(0, "Error")

window = tk.Tk()
window.title("My Calculator")

entry = tk.Entry(window, font=("Arial", 20), width=15, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

buttons = ["7", "8", "9", "/",
           "4", "5", "6", "*",
           "1", "2", "3", "-",
           "0", ".", "=", "+"]

row, col = 1, 0
for b in buttons:
    if b == "=":
        cmd = calculate
    else:
        cmd = lambda v=b: click(v)
    tk.Button(window, text=b, font=("Arial", 16), width=4, height=2,
              command=cmd).grid(row=row, column=col)
    col += 1
    if col == 4:
        col = 0
        row += 1

tk.Button(window, text="C", font=("Arial", 16), width=19, height=2,
          command=clear).grid(row=row, column=0, columnspan=4)

window.mainloop()
