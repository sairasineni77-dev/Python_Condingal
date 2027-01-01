import tkinter as tk
import random


def play(user_choice):
    computer_choice = random.choice(["Rock", "Paper", "Scissors"])

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors")
        or (user_choice == "Paper" and computer_choice == "Rock")
        or (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    user_label.config(text=f"Your Choice: {user_choice}")
    comp_label.config(text=f"Computer Choice: {computer_choice}")
    result_label.config(text=result)


root = tk.Tk()
root.geometry("400x400")
root.title("Length Converter App")

title_label = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"))
title_label.pack(pady=20)

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

rock_btn = tk.Button(button_frame, text="Rock", width=10, font=("Arial", 11), command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(button_frame, text="Paper", width=10, font=("Arial", 11), command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(button_frame, text="Scissors", width=10, font=("Arial", 11), command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=5)

user_label = tk.Label(root, text="Your Choice: ", font=("Arial", 12))
user_label.pack(pady=10)

comp_label = tk.Label(root, text="Computer Choice: ", font=("Arial", 12))
comp_label.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"))
result_label.pack(pady=20)

root.mainloop()