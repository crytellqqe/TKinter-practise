from tkinter import *
from tkinter import ttk

def finish():
    root.destroy()

root = Tk()
root.title("AutoClicker")
root.geometry("800x600+900+250")
root.resizable(False, False)
root.protocol("WM_DELETE_WINDOW", finish)

root.mainloop()