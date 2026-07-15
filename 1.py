from tkinter import *
from tkinter import messagebox
import random

# Створення головного вікна
window = Tk()
window.title("Морський бій")

# Список усіх кнопок поля 
buttons = []

# Ігрові змінні 
ships = []
shots = 0
hits = 0
maxShots = 15

# Текст лічильника
statusVar = StringVar()


def updateStatus():
    statusVar.set("Пострілів: " + str(shots) + " / " + str(maxShots) +
                   "    Влучань: " + str(hits) + " / 5")


def setText(id, symbol):
    if symbol == "X":
        color = "#1e8c4a"   
    else:
        color = "#95a5a6"   

    # id від 1 до 25, а в списку buttons індекси від 0
    buttons[id - 1].config(text=symbol, bg=color,
                            disabledforeground="black", state=DISABLED)


def buttonClick(id):
    global shots, hits

    shots += 1

    if id in ships:
        hits += 1
        setText(id, "X")
    else:
        setText(id, "O")

    updateStatus()
    updateStatus()
    # пiдказка 1
    if shots == 10:
      ship = random.choice(ships)
      row = (ship - 1) // 5 + 1

      messagebox.showinfo(
        "Підказка",
        "Один із кораблів знаходиться у " + str(row) + "-му рядку."
    )
   
    # пiдказка 2
    if shots == 11 and hits < 3:
     ship = random.choice(ships)
     row = (ship - 1) // 5 + 1

     messagebox.showinfo(
        "Підказка",
        "У вас менше 3 влучань.\nОдин із кораблів знаходиться у " + str(row) + "-му рядку."
    )
    # пiдказка 3
     if hits == 4:
      for ship in ships:
        if buttons[ship - 1]["text"] == "":
            row = (ship - 1) // 5 + 1

            messagebox.showinfo(
                "Підказка",
                "Залишився лише один корабель!\nВін знаходиться у " + str(row) + "-му рядку."
            )
            break


# Перевірка перемоги
    if hits == 5:
      shots == maxShots
    ...

    # Перевірка перемоги
    if hits == 5:
        messagebox.showinfo(
            "Гру завершено",
            "Ви перемогли!\nПострілів: " + str(shots)
        )
        newGame()

    # Перевірка поразки
    elif shots == maxShots:
        messagebox.showwarning(
            "Гру завершено",
            "Ви програли!\nКораблі були тут: " + str(sorted(ships))
        )
        newGame()


def newGame():
    global ships, shots, hits

    # Нове розташування кораблів і скидання лічильників
    ships = random.sample(range(1, 26), 5)
    shots = 0
    hits = 0
    updateStatus()
    

    # Повернення кнопок 
    for b in buttons:
        b.config(text="", bg="lightpink", state=NORMAL)


def askNewGame():
    answer = messagebox.askyesno("Нова гра", "Почати нову гру?")
    if answer:
        newGame()


# Лічильник пострілів/влучань зверху
statusLabel = Label(window, textvariable=statusVar, font=("Arial", 12))
statusLabel.grid(row=0, column=0, columnspan=5, pady=5)

# Створення поля 5x5 через цикл
for i in range(25):
    row = i // 5 + 1          # +1 бо рядок 0 зайнятий лічильником
    col = i % 5
    id = i + 1

    b = Button(window, text="", bg="lightpink", activebackground="hotpink")
    b.grid(row=row, column=col, ipadx=20, ipady=20)
    b.config(command=lambda id=id: buttonClick(id))
    buttons.append(b)

# Кнопка нової гри
newButton = Button(window, text="Нова гра", command=askNewGame)
newButton.grid(row=6, column=0, columnspan=5, sticky="snew")

# Запуск першої гри
newGame()

# Запуск програми
window.mainloop()