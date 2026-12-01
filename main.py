import tkinter as tk
import random

CARD_SIZE = 128
PAIRS = 10
MOVE_LIMIT = 18
BG = "#2b2b2b"
ACCENT = "#4a6fa5"
WIN_W = 5 * (CARD_SIZE + 8) + 40
WIN_H = 4 * (CARD_SIZE + 8) + 130

names = ['raspberry', 'corn', 'aubergine', 'pumpkin', 'lemon',
         'strawberry', 'watermelon', 'orange', 'cucumber', 'carrot']

root = tk.Tk()
root.title("Memory")
root.configure(bg=BG)
root.resizable(False, False)
x = (root.winfo_screenwidth() - WIN_W) // 2
y = (root.winfo_screenheight() - WIN_H) // 2
root.geometry(f"{WIN_W}x{WIN_H}+{x}+{y}")

factor = 512 // CARD_SIZE
images = {n: tk.PhotoImage(file=f"images/{n}.png").subsample(factor) for n in names}

card_back = tk.PhotoImage(width=CARD_SIZE, height=CARD_SIZE)
card_back.put("#4a6fa5", to=(0, 0, CARD_SIZE, CARD_SIZE))
card_back.put("#34527d", to=(6, 6, CARD_SIZE - 6, CARD_SIZE - 6))

cards = []
buttons = []
flipped = []
matches = 0
moves = 0
locked = False

start_frame = tk.Frame(root, bg=BG)
game_frame = tk.Frame(root, bg=BG)
end_frame = tk.Frame(root, bg=BG)

def show(frame):
    for f in (start_frame, game_frame, end_frame):
        f.pack_forget()
    frame.pack(expand=True, fill="both")

def make_button(parent, text, command):
    return tk.Button(parent, text=text, command=command, font=("Arial", 18, "bold"),
                     width=14, bg=ACCENT, fg="white", activebackground="#34527d",
                     activeforeground="white", relief="flat", bd=0, pady=8, cursor="hand2")

tk.Label(start_frame, text="Memory", font=("Arial", 64, "bold"),
         bg=BG, fg="white").pack(pady=(WIN_H // 4, 10))
tk.Label(start_frame, text=f"Найди все пары за {MOVE_LIMIT} ходов",
         font=("Arial", 16), bg=BG, fg="#bbbbbb").pack(pady=(0, 40))
make_button(start_frame, "Старт", lambda: start_game()).pack()

header = tk.Frame(game_frame, bg=BG)
header.pack(fill="x", padx=20, pady=(15, 5))
moves_label = tk.Label(header, font=("Arial", 18, "bold"), bg=BG, fg="white")
moves_label.pack(side="left")
pairs_label = tk.Label(header, font=("Arial", 18, "bold"), bg=BG, fg="white")
pairs_label.pack(side="right")

board = tk.Frame(game_frame, bg=BG)
board.pack(pady=10)

end_title = tk.Label(end_frame, font=("Arial", 54, "bold"), bg=BG)
end_title.pack(pady=(WIN_H // 5, 10))
end_info = tk.Label(end_frame, font=("Arial", 18), bg=BG, fg="#bbbbbb")
end_info.pack(pady=(0, 40))
make_button(end_frame, "Играть снова", lambda: start_game()).pack(pady=5)
make_button(end_frame, "Выход", root.destroy).pack(pady=5)

def update_labels():
    moves_label.config(text=f"Ходы: {moves} / {MOVE_LIMIT}")
    pairs_label.config(text=f"Пары: {matches} / {PAIRS}")

def end_game(won):
    if won:
        end_title.config(text="Победа!", fg="#6fcf73")
        end_info.config(text=f"Все пары найдены за {moves} ходов")
    else:
        end_title.config(text="Поражение", fg="#e05555")
        end_info.config(text=f"Ходы закончились. Найдено пар: {matches} из {PAIRS}")
    show(end_frame)

def check_match():
    global flipped, matches, locked
    i, j = flipped
    if cards[i] == cards[j]:
        matches += 1
    else:
        buttons[i].config(image=card_back, state="normal")
        buttons[j].config(image=card_back, state="normal")
    flipped = []
    locked = False
    update_labels()
    if matches == PAIRS:
        end_game(True)
    elif moves >= MOVE_LIMIT:
        end_game(False)

def flip(idx):
    global moves, locked
    if locked or idx in flipped:
        return
    buttons[idx].config(image=images[cards[idx]], state="disabled")
    flipped.append(idx)
    if len(flipped) == 2:
        moves += 1
        locked = True
        update_labels()
        root.after(600, check_match)

def start_game():
    global cards, buttons, flipped, matches, moves, locked
    cards = names * 2
    random.shuffle(cards)
    buttons = []
    flipped = []
    matches = 0
    moves = 0
    locked = False
    for w in board.winfo_children():
        w.destroy()
    for i in range(PAIRS * 2):
        btn = tk.Button(board, image=card_back, bd=0, highlightthickness=0,
                        relief="flat", bg=BG, activebackground=BG,
                        disabledforeground=BG, cursor="hand2",
                        command=lambda idx=i: flip(idx))
        btn.grid(row=i // 5, column=i % 5, padx=4, pady=4)
        buttons.append(btn)
    update_labels()
    show(game_frame)

show(start_frame)
root.mainloop()
