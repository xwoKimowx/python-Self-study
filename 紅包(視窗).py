import tkinter as tk , random , sys
from tkinter import simpledialog, messagebox

while True:
    幾張=int(simpledialog.askinteger("Input", "共有幾張?"))
    幾人=int(simpledialog.askinteger("Input", "共有幾人?"))
    if 幾張 is None or 幾人 is None or 幾張<幾人 or 幾張==幾人:
        messagebox.showerror("Error", "不夠分，請重新輸入。")
    else:
        break



for i in range(幾人-1):
    while True:
        下一個=int(simpledialog.askinteger("Input", "抽按 0，結束按 1:"))
        if 下一個==0:
            break
        elif 下一個==1:
            sys.exit()
        else:
            messagebox.showerror("Error", "輸入有誤，重新輸入")

    最多=幾張//2
    領到=random.randint(1,最多)
    幾張=幾張-領到
    messagebox.showinfo("Error", "你領到"+str(領到))
messagebox.showinfo("Error", "最後剩"+str(幾張)+"張拿走")
