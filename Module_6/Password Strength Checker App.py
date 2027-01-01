import tkinter as tk


def check_strength(*args):
    password = entry.get()
    length = len(password)

    if length == 0:
        result_label.config(text="", fg="black")
    elif length <= 5:
        result_label.config(text="Weak", fg="red")
    elif length <= 8:
        result_label.config(text="Medium", fg="gold")
    elif length <= 12:
        result_label.config(text="Strong", fg="lightgreen")
    else:
        result_label.config(text="Very Strong", fg="darkgreen")


root = tk.Tk()
root.geometry("400x400")
root.title("Length Converter App")

prompt_label = tk.Label(root, text="Enter your password:", font=("Arial", 12))
prompt_label.pack(pady=(60, 10))

entry = tk.Entry(root, show="*", font=("Arial", 14), width=25)
entry.pack(pady=10)
entry.bind("<KeyRelease>", check_strength)

button = tk.Button(root, text="Check Strength", font=("Arial", 11), command=check_strength)
button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"))
result_label.pack(pady=20)

root.mainloop()