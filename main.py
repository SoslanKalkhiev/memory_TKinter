import tkinter as tk
from tkinter import messagebox
import random

def check_match():
    global flipped, matches
    idx1, idx2 = flipped
    if cards[idx1] == cards[idx2]:
        matches += 1
        if matches == len(cards) // 2:
            messagebox.showinfo("Победа!", "Вы нашли все пары!")
    else:
        buttons[idx1].config(image=card_back, state="normal")
        buttons[idx2].config(image=card_back, state="normal")
    flipped = []

def flip(idx):
    if len(flipped) < 2 and idx not in flipped:
        buttons[idx].config(image=images[cards[idx]], state="disabled")
        flipped.append(idx)
        if len(flipped) == 2:
            root.after(500, check_match)

root = tk.Tk()
root.title("Memory Game")

names = ['raspberry', 'corn', 'aubergine', 'pumpkin', 'lemon', 
         'strawberry', 'watermelon', 'orange', 'cucumber', 'carrot']
cards = names * 2
random.shuffle(cards)

images = {name: tk.PhotoImage(file=f"images/{name}.png") for name in names}
card_back = tk.PhotoImage(width=100, height=100)

buttons = []
flipped = []
matches = 0

for i in range(20):
    btn = tk.Button(root, image=card_back, command=lambda idx=i: flip(idx))
    btn.grid(row=i//5, column=i%5)
    buttons.append(btn)

root.mainloop()
