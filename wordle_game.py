import tkinter as tk
from tkinter import messagebox
import random

# A simple list of 5-letter words. (You can add more!)
WORD_LIST =[
    "APPLE", "BRAIN", "CRANE", "DANCE", "EAGLE", 
    "FLAME", "GRAPE", "HOUSE", "IMAGE", "JUICE", 
    "KNIFE", "LEMON", "MOUSE", "NURSE", "OCEAN", 
    "PLANT", "QUEEN", "RIVER", "SNAKE", "TRAIN", 
    "UNCLE", "VOICE", "WATER", "YOUTH", "ZEBRA"
]

class WordleGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Wordle")
        self.root.geometry("400x550")
        self.root.configure(bg="#121213") 
        self.root.resizable(False, False)

        # Game State Variables
        self.target_word = random.choice(WORD_LIST)
        self.current_row = 0
        self.current_col = 0
        self.guesses = [["" for _ in range(5)] for _ in range(6)]
        
        # Build UI and bind keyboard events
        self.setup_ui()
        self.root.bind("<Key>", self.handle_keypress)

    def setup_ui(self):
        # Title
        self.title_label = tk.Label(
            self.root, text="WORDLE", font=("Helvetica", 28, "bold"), 
            bg="#121213", fg="white"
        )
        self.title_label.pack(pady=20)

        # Frame to hold the 6x5 grid
        self.grid_frame = tk.Frame(self.root, bg="#121213")
        self.grid_frame.pack()

        # Create the grid of labels
        self.labels = [[None for _ in range(5)] for _ in range(6)]

        for r in range(6):
            for c in range(5):
                lbl = tk.Label(
                    self.grid_frame, text="", width=4, height=2,
                    font=("Helvetica", 24, "bold"), bg="#121213", fg="white",
                    relief="solid", borderwidth=2, highlightbackground="#3a3a3c", highlightthickness=1
                )
                lbl.grid(row=r, column=c, padx=5, pady=5)
                self.labels[r][c] = lbl

    def handle_keypress(self, event):
        # Stop registering keys if game is over
        if self.current_row >= 6:
            return 

        key = event.keysym

        if key == "BackSpace":
            # Handle delete
            if self.current_col > 0:
                self.current_col -= 1
                self.guesses[self.current_row][self.current_col] = ""
                self.update_grid()

        elif key == "Return":
            # Handle submit
            if self.current_col == 5:
                self.check_guess()
            else:
                messagebox.showwarning("Warning", "Not enough letters!")

        elif event.char.isalpha() and len(event.char) == 1:
            # Handle typing A-Z
            if self.current_col < 5:
                self.guesses[self.current_row][self.current_col] = event.char.upper()
                self.current_col += 1
                self.update_grid()

    def update_grid(self):
        """Updates the text on the labels based on the current guesses array."""
        for r in range(6):
            for c in range(5):
                self.labels[r][c].config(text=self.guesses[r][c])

    def check_guess(self):
        """Validates the guess, applies colors, and checks for win/loss."""
        guess = "".join(self.guesses[self.current_row])
        
        # Count letters in target word to handle duplicate letter logic (Yellows)
        target_counts = {}
        for char in self.target_word:
            target_counts[char] = target_counts.get(char, 0) + 1

        # Default colors to Dark Gray
        colors = ["#3a3a3c"] * 5

        # First pass: Check for Green letters (correct letter, correct spot)
        for i in range(5):
            if guess[i] == self.target_word[i]:
                colors[i] = "#538d4e" # Green
                target_counts[guess[i]] -= 1

        # Second pass: Check for Yellow letters (correct letter, wrong spot)
        for i in range(5):
            if colors[i] == "#3a3a3c" and guess[i] in target_counts and target_counts[guess[i]] > 0:
                colors[i] = "#b59f3b" # Yellow
                target_counts[guess[i]] -= 1

        # Apply the colors to the UI
        for i in range(5):
            self.labels[self.current_row][i].config(bg=colors[i], fg="white")

        # Check win or loss conditions
        if guess == self.target_word:
            messagebox.showinfo("Winner!", f"Congratulations! You guessed the word in {self.current_row + 1} tries!")
            self.current_row = 6 # Ends the game
        else:
            self.current_row += 1
            self.current_col = 0
            if self.current_row == 6:
                messagebox.showinfo("Game Over", f"Out of guesses! The word was {self.target_word}")

# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = WordleGame(root)
    root.mainloop()