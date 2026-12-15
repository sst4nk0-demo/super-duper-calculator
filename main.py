
import tkinter as tk
from tkinter import messagebox

def add_number():
    number = int(entry.get())
    result = number + undefined_variable
    result_label.config(text=result)

def clear():
    entry.delete(0, END)

def show_info():
    messagebox.showinfo("Информация", user_name)

def change_color():
    root.configure(bg="not_a_color")

def calculate():
    value = entry.get()
    result = value / 2
    result_label.config(text=result)

root = tk.Tk()
root.title("Супер калькулятор")
root.geometry("350x300")

title = tk.Label(
    root,
    text="Мой калькулятор",
    font=("Arial", 16)
)
title.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=10)

tk.Button(
    root,
    text="Сложить",
    command=add_number
).pack(pady=5)

tk.Button(
    root,
    text="Очистить",
    command=clear
).pack(pady=5)

tk.Button(
    root,
    text="Информация",
    command=show_info
).pack(pady=5)

tk.Button(
    root,
    text="Изменить цвет",
    command=change_color
).pack(pady=5)

tk.Button(
    root,
    text="Вычислить",
    command=calculate
).pack(pady=5)

result_label = tk.Label(root, text="Результат: ")
result_label.pack(pady=10)

root.mainloop()
