from tkinter import *
from tkinter.ttk import *

from time import strftime

win = Tk()
win.title("Clock")

def time():
    h = int(strftime("%H"))
    m = int(strftime("%M"))
    s = int(strftime("%S"))
    tz = (strftime("%Z"))

    a_p = "AM" if(h < 12) else "PM"
    com = f"{h}:{m}:{s} {a_p} {tz}"

    show.config(text = com)

    show.after(1000, time)

show = Label(win, font = ("Arial", 40, "bold"), background = "yellow", foreground = "blue")
show.pack()

time()

win.mainloop()