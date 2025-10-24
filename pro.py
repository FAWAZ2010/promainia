import tkinter as tk
import random

def play(user_choice):
    options = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(options)
    result = ""

    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        result = "You win!"
    else:
        result = "Computer wins!"

    result_label.config(text=f"Your choice: {user_choice}\nComputer's choice: {computer_choice}\n{result}")

def reset_game():
    result_label.config(text="Make your move!")

root = tk.Tk()
root.title("Rock, Paper, Scissors")
root.geometry("300x300")
root.resizable(False, False)

title_label = tk.Label(root, text="Rock, Paper, Scissors", font=("Helvetica", 16))
title_label.pack(pady=10)

result_label = tk.Label(root, text="Make your move!", font=("Helvetica", 12), wraplength=250)
result_label.pack(pady=20)

button_frame = tk.Frame(root)
button_frame.pack()

choices = ['Rock', 'Paper', 'Scissors']
for choice in choices:
    btn = tk.Button(button_frame, text=choice, width=10, command=lambda c=choice: play(c))
    btn.pack(side=tk.LEFT, padx=5)

reset_btn = tk.Button(root, text="Reset", command=reset_game)
reset_btn.pack(pady=10)

root.mainloop()