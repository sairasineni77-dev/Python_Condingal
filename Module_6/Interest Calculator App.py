import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        principal = float(principal_entry.get())
        time = float(time_entry.get())
        rate = float(rate_entry.get())

        simple_interest = (principal * rate * time) / 100
        amount = principal * ((1 + rate / 100) ** time)
        compound_interest = amount - principal

        si_result_label.config(text=f"Simple Interest: ${simple_interest:.2f}")
        ci_result_label.config(text=f"Compound Interest: ${compound_interest:.2f}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers for all fields.")

window = tk.Tk()
window.title("Interest Calculator App")
window.geometry("400x400")
window.config(bg="#F0F4F8")

heading = tk.Label(
    window,
    text="Interest Calculator",
    font=("Arial", 16, "bold"),
    bg="#F0F4F8",
    fg="#1E3A5F"
)
heading.grid(row=0, column=0, columnspan=2, pady=20)

principal_label = tk.Label(window, text="Principal Amount ($):", font=("Arial", 11), bg="#F0F4F8", fg="#333333")
principal_label.grid(row=1, column=0, padx=15, pady=10, sticky="w")
principal_entry = tk.Entry(window, font=("Arial", 11), width=18)
principal_entry.grid(row=1, column=1, padx=10, pady=10)

time_label = tk.Label(window, text="Time Period (years):", font=("Arial", 11), bg="#F0F4F8", fg="#333333")
time_label.grid(row=2, column=0, padx=15, pady=10, sticky="w")
time_entry = tk.Entry(window, font=("Arial", 11), width=18)
time_entry.grid(row=2, column=1, padx=10, pady=10)

rate_label = tk.Label(window, text="Rate of Interest (%):", font=("Arial", 11), bg="#F0F4F8", fg="#333333")
rate_label.grid(row=3, column=0, padx=15, pady=10, sticky="w")
rate_entry = tk.Entry(window, font=("Arial", 11), width=18)
rate_entry.grid(row=3, column=1, padx=10, pady=10)

calc_button = tk.Button(
    window,
    text="Calculate",
    font=("Arial", 12, "bold"),
    bg="#2B6CB0",
    fg="white",
    padx=20,
    pady=6,
    command=calculate_interest
)
calc_button.grid(row=4, column=0, columnspan=2, pady=20)

si_result_label = tk.Label(window, text="Simple Interest: $0.00", font=("Arial", 12, "bold"), bg="#F0F4F8", fg="#2F855A")
si_result_label.grid(row=5, column=0, columnspan=2, pady=5)

ci_result_label = tk.Label(window, text="Compound Interest: $0.00", font=("Arial", 12, "bold"), bg="#F0F4F8", fg="#2B6CB0")
ci_result_label.grid(row=6, column=0, columnspan=2, pady=5)

window.mainloop()