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
root.resizable(False, False)
root.configure(bg="#2b2b2b", padx=10, pady=10)

names = ['raspberry', 'corn', 'aubergine', 'pumpkin', 'lemon',
         'strawberry', 'watermelon', 'orange', 'cucumber', 'carrot']
cards = names * 2
random.shuffle(cards)

images = {name: tk.PhotoImage(file=f"images/{name}.png") for name in names}

card_w = max(img.width() for img in images.values())
card_h = max(img.height() for img in images.values())

card_back = tk.PhotoImage(width=card_w, height=card_h)
card_back.put("#4a6fa5", to=(0, 0, card_w, card_h))
card_back.put("#34527d", to=(4, 4, card_w - 4, card_h - 4))

buttons = []
flipped = []
matches = 0

for i in range(20):
    btn = tk.Button(
        root,
        image=card_back,
        width=card_w,
        height=card_h,
        bd=0,
        highlightthickness=0,
        relief="flat",
        bg="#2b2b2b",
        activebackground="#2b2b2b",
        command=lambda idx=i: flip(idx),
    )
    btn.grid(row=i // 5, column=i % 5, padx=4, pady=4)
    buttons.append(btn)

root.mainloop()
