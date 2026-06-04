from tkinter import *
from tkinter import messagebox

# Функція підрахунку голосних
def count_vowels():
    text = entry.get()

    # Вибір набору голосних
    if var.get() == 1:
        vowels = "аеєиіїоуюяАЕЄИІЇОУЮЯ"
    elif var.get() == 2:
        vowels = "aeiouAEIOU"
    else:
        messagebox.showwarning("Помилка", "Оберіть тип голосних!")
        return

    count = 0

    for letter in text:
        if letter in vowels:
            count += 1

    result_label.config(text=f"Кількість голосних: {count}")

# Створення головного вікна
window = Tk()
window.title("Підрахунок голосних")
window.geometry("450x300")

# Заголовок
title = Label(window, text="Підрахунок голосних букв", font=("Arial", 14))
title.pack(pady=10)

# Введення тексту
label = Label(window, text="Введіть текст:")
label.pack()

entry = Entry(window, width=45)
entry.pack(pady=5)

# Меню вибору
menu_label = Label(window, text="Оберіть тип голосних:")
menu_label.pack(pady=10)

var = IntVar()

radio1 = Radiobutton(window, text="1 - Українські голосні", variable=var, value=1)
radio1.pack()

radio2 = Radiobutton(window, text="2 - Англійські голосні", variable=var, value=2)
radio2.pack()

# Кнопка
button = Button(window, text="Порахувати", command=count_vowels)
button.pack(pady=15)

# Вивід результату
result_label = Label(window, text="", font=("Arial", 12))
result_label.pack()

# Запуск програми
window.mainloop()