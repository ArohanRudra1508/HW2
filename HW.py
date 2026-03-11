from tkinter import *
import tkinter.font as font
win = Tk()
win.title("Euro to Rupee Converter")
def Convert():
    eur_val = ent.get()
    if(eur_val.replace('.','', 1).isdigit()):
        err.grid_forget()
        rup_val = float(eur_val) * 107
        lab3.config(text = f"Approx. amount in Indian Rupees is: ₹ {rup_val:.2f}")
lab = Label(win, text = "Euros to Indian Rupees")
lab.pack()
fra = Frame(win)
fra.pack(pady = 20)
lab2 = Label(fra, text = "Enter the amount in Euros:")
lab2.grid(row = 0, column = 0)
ent = Entry(fra)
ent.grid(row = 0, column = 1)
lab3 = Label(fra)
lab3.grid(row = 2, column = 0, columnspan = 2, pady = 10)
err = Label(fra, text = "Please enter a valid input!", font = font.Font(size = 20), fg = "red")
err.grid(row = 3, column = 0, columnspan = 2, pady = 10)
btn = Button(fra, text = "Convert", width = 5, height = 2, fg = "green", bg = "blue", command = Convert)
btn.grid(row = 4, column = 0, columnspan = 2, pady = 10)

win.mainloop()