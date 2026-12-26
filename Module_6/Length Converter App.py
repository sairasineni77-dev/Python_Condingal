from tkinter import *

window = Tk()
window.title("Length Converter App")
window.geometry("400x400")
window.configure(bg="#e8f1f5")

title_label = Label(window, text="Inches to Centimeters Converter", bg="#e8f1f5", fg="#004a7c", font=("Arial", 14, "bold"))
title_label.pack(pady=20)

frame = Frame(window, bg="#e8f1f5")
frame.pack(pady=10)

Label(frame, text="Enter Length (inches):", bg="#e8f1f5", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=10)
inches_entry = Entry(frame, font=("Arial", 11), width=15)
inches_entry.grid(row=0, column=1, padx=10, pady=10)

def convert_length():
    inches = float(inches_entry.get())
    centimeters = inches * 2.54
    result_label.config(text=f"{inches} inches = {centimeters:.2f} cm")

convert_button = Button(window, text="Convert to cm", command=convert_length, bg="#005691", fg="white", font=("Arial", 11, "bold"), padx=15, pady=6)
convert_button.pack(pady=15)

result_label = Label(window, text="", bg="#e8f1f5", fg="#004a7c", font=("Arial", 13, "bold"))
result_label.pack(pady=15)

window.mainloop()
