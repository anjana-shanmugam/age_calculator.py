from tkinter import *
from datetime import datetime

window = Tk()
window.title("Age Calculator")
window.geometry("300x200")

lbl1 = Label(window, text="Enter Month:", bg="pink", fg="white")
lbl2 = Label(window, text="Enter Day:", bg="pink", fg="white")
lbl3 = Label(window, text="Enter Year:", bg="pink", fg="white")

lbl1.grid(row=0, column=0, padx=5, pady=5)
lbl2.grid(row=1, column=0, padx=5, pady=5)
lbl3.grid(row=2, column=0, padx=5, pady=5)

entry_month = Entry(window)
entry_day = Entry(window)
entry_year = Entry(window)

entry_month.grid(row=0, column=1, padx=5, pady=5)
entry_day.grid(row=1, column=1, padx=5, pady=5)
entry_year.grid(row=2, column=1, padx=5, pady=5)

def calculate_age():

    if entry_day.get() == "" or entry_month.get() == "" or entry_year.get() == "":
        label_result.config(text="Please fill all fields!")
        return

    try:
        
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        today = datetime.today()

        age = today.year - year
        if (today.month, today.day) < (month, day):
            age -= 1

        label_result.config(text=f"Your Age: {age} years")

    except ValueError:
        label_result.config(text="Enter valid numbers!")

btn = Button(window, text="Calculate Age", command=calculate_age)
btn.grid(row=3, column=0, columnspan=2, pady=10)

label_result = Label(window, text="", bg="lightblue")
label_result.grid(row=4, column=0, columnspan=2, pady=10)


window.mainloop()
