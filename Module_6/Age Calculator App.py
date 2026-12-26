from tkinter import *
from datetime import date

window = Tk()
window.title("Age Calculator App")
window.geometry("400x400")
window.configure(bg="#f0f4f8")

frame = Frame(window, bg="#f0f4f8")
frame.pack(pady=20)

Label(frame, text="Name:", bg="#f0f4f8", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=8, sticky="e")
name_entry = Entry(frame, font=("Arial", 11))
name_entry.grid(row=0, column=1, padx=10, pady=8)

Label(frame, text="Date (DD):", bg="#f0f4f8", font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=8, sticky="e")
day_entry = Entry(frame, font=("Arial", 11))
day_entry.grid(row=1, column=1, padx=10, pady=8)

Label(frame, text="Month (MM):", bg="#f0f4f8", font=("Arial", 11)).grid(row=2, column=0, padx=10, pady=8, sticky="e")
month_entry = Entry(frame, font=("Arial", 11))
month_entry.grid(row=2, column=1, padx=10, pady=8)

Label(frame, text="Year (YYYY):", bg="#f0f4f8", font=("Arial", 11)).grid(row=3, column=0, padx=10, pady=8, sticky="e")
year_entry = Entry(frame, font=("Arial", 11))
year_entry.grid(row=3, column=1, padx=10, pady=8)

def calculate_age():
    name = name_entry.get()
    day = int(day_entry.get())
    month = int(month_entry.get())
    year = int(year_entry.get())
    
    today = date.today()
    age = today.year - year - ((today.month, today.day) < (month, day))
    
    result_label.config(text=f"Hello {name}! Your present age is {age} years.")

calc_button = Button(window, text="Calculate Age", command=calculate_age, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), padx=15, pady=5)
calc_button.pack(pady=10)

result_label = Label(window, text="", bg="#f0f4f8", fg="#1a365d", font=("Arial", 11, "bold"), wraplength=350)
result_label.pack(pady=15)

window.mainloop()
