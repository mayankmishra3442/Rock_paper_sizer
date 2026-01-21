import random
import tkinter as tk
from tkinter import messagebox

class RockPaperScissors:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock-Paper-Scissors Game")
        self.root.geometry("400x300")

        self.choices = ['rock', 'paper', 'scissors']
        self.wins = {'rock': 'scissors', 'paper': 'rock', 'scissors': 'paper'}
        self.user_score = 0
        self.computer_score = 0

        # Labels
        self.title_label = tk.Label(root, text="Rock-Paper-Scissors", font=("Arial", 16))
        self.title_label.pack(pady=10)

        self.score_label = tk.Label(root, text=f"Scores - You: {self.user_score}, Computer: {self.computer_score}", font=("Arial", 12))
        self.score_label.pack(pady=5)

        self.result_label = tk.Label(root, text="", font=("Arial", 12))
        self.result_label.pack(pady=5)

        # Buttons
        self.button_frame = tk.Frame(root)
        self.button_frame.pack(pady=10)

        self.rock_button = tk.Button(self.button_frame, text="Rock", command=lambda: self.play('rock'), width=10)
        self.rock_button.grid(row=0, column=0, padx=5)

        self.paper_button = tk.Button(self.button_frame, text="Paper", command=lambda: self.play('paper'), width=10)
        self.paper_button.grid(row=0, column=1, padx=5)

        self.scissors_button = tk.Button(self.button_frame, text="Scissors", command=lambda: self.play('scissors'), width=10)
        self.scissors_button.grid(row=0, column=2, padx=5)

        # Play again button (initially hidden)
        self.play_again_button = tk.Button(root, text="Play Again", command=self.reset, state=tk.DISABLED)
        self.play_again_button.pack(pady=10)

    def play(self, user_choice):
        computer_choice = random.choice(self.choices)
        self.result_label.config(text=f"You chose: {user_choice}\nComputer chose: {computer_choice}")

        if user_choice == computer_choice:
            result = "It's a tie!"
        elif self.wins[user_choice] == computer_choice:
            result = "You win!"
            self.user_score += 1
        else:
            result = "Computer wins!"
            self.computer_score += 1

        self.result_label.config(text=self.result_label.cget("text") + f"\n{result}")
        self.score_label.config(text=f"Scores - You: {self.user_score}, Computer: {self.computer_score}")

        # Disable choice buttons and enable play again
        self.rock_button.config(state=tk.DISABLED)
        self.paper_button.config(state=tk.DISABLED)
        self.scissors_button.config(state=tk.DISABLED)
        self.play_again_button.config(state=tk.NORMAL)

    def reset(self):
        self.result_label.config(text="")
        self.rock_button.config(state=tk.NORMAL)
        self.paper_button.config(state=tk.NORMAL)
        self.scissors_button.config(state=tk.NORMAL)
        self.play_again_button.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissors(root)
    root.mainloop()
