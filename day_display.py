from tkinter import *
from time import strftime

window = Tk()
window.title("digital clock")

def time():
    time_label = strftime("%A")
    clock_label.config(text=f"today is {time_label}")
    clock_label.after(1000,time)

clock_label = Label(window,font=("Calibri",40,"bold"),background="orange",fg="white")
clock_label.pack(anchor="center")
time()



window.mainloop()