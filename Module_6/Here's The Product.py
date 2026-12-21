import tkinter as tk

def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        product = num1 * num2
        if product.is_integer():
            product = int(product)
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, f"Product: {product}")
    except ValueError:
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, "Please enter valid numbers.")

window = tk.Tk()
window.title("Here's the Product")
window.geometry("350x250")

label1 = tk.Label(window, text="Enter First Number:")
label1.pack(pady=5)

entry1 = tk.Entry(window)
entry1.pack(pady=5)

label2 = tk.Label(window, text="Enter Second Number:")
label2.pack(pady=5)

entry2 = tk.Entry(window)
entry2.pack(pady=5)

calc_button = tk.Button(window, text="Calculate Product", command=calculate_product)
calc_button.pack(pady=10)

result_text = tk.Text(window, height=2, width=30)
result_text.pack(pady=5)

window.mainloop()
