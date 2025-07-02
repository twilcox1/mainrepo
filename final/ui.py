from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("600x600")
frm = ttk.Frame(root, padding=10)
frm.grid()
ttk.Label(frm, text="Test").grid(column=0, row=0)


root.mainloop()
