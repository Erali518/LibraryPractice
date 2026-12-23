import tkinter as tk
from tkinter import messagebox
from models import books
from library import add_book
from search import search
from borrow import borrow, give_back

shown = []

def refresh():
    found = search(search_entry.get())
    shown[:] = [b for b in books if b.title in found]
    box.delete(0, tk.END)
    for b in shown:
        state = "бос" if b.available else "берілген"
        box.insert(tk.END, f"{b.title} - {b.author}, {b.year} ({state})")

def add():
    try:
        add_book(title_entry.get(), author_entry.get(), int(year_entry.get()))
    except ValueError:
        messagebox.showerror("Қате", "Кітап атауы немесе жылы қате")
        return
    search_entry.delete(0, tk.END)
    refresh()

def change(action):
    if not box.curselection():
        messagebox.showinfo("Ескерту", "Тізімнен кітапты таңдаңыз")
        return
    messagebox.showinfo("Нәтиже", action(shown[box.curselection()[0]]))
    refresh()

def field(text):
    tk.Label(window, text=text).pack()
    entry = tk.Entry(window, width=50)
    entry.pack()
    return entry

window = tk.Tk()
window.title("Кітапхана қорын басқару")
title_entry = field("Кітап атауы")
author_entry = field("Авторы")
year_entry = field("Шыққан жылы")
tk.Button(window, text="Кітап қосу", command=add).pack(pady=6)
search_entry = field("Атауы бойынша іздеу")
tk.Button(window, text="Іздеу", command=refresh).pack(pady=6)
box = tk.Listbox(window, width=60, height=10)
box.pack(padx=20)
tk.Button(window, text="Кітапты беру", command=lambda: change(borrow)).pack(pady=4)
tk.Button(window, text="Кітапты қайтару", command=lambda: change(give_back)).pack(pady=4)
refresh()
window.mainloop()
