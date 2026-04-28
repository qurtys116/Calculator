# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox
import math

# Глобальные переменные для хранения состояния
первое_число = 0
операция = None
память = 0
новый_ввод = True
точка_уже_была = False


def нажать_цифру(цифра):
    # добавим защиту от дурака
    global новый_ввод, точка_уже_была

    текущий = экран.get()

    if новый_ввод:
        # если только что нажали операцию - очищаем экран
        экран.delete(0, tk.END)
        новый_ввод = False
        точка_уже_была = False
        текущий = ""

    # запрещаем больше одной точки в числе
    if цифра == '.':
        if точка_уже_была:
            return
        точка_уже_была = True
        # если поле пустое и ставим точку - добавляем ноль
        if экран.get() == "":
            экран.insert(tk.END, "0.")
            return

    # если поле пустое и не точка - просто вставляем
    if экран.get() == "" and цифра != '.':
        экран.insert(tk.END, цифра)
    else:
        экран.insert(tk.END, цифра)


def нажать_операцию(знак):
    # костыль для обработки нажатий - старый велосипед, но работает
    global первое_число, операция, новый_ввод, точка_уже_была

    try:
        # если поле не пустое - сохраняем число
        if экран.get():
            первое_число = float(экран.get())
        else:
            первое_число = 0

        операция = знак
        новый_ввод = True
        точка_уже_была = False

        # для красоты можно показать что-то в статусе, но не обязательно
        статус_бар.config(text=f"Операция: {знак}")
    except ValueError:
        messagebox.showerror("Ошибка", "Что-то пошло не так...")
        очистить_все()


def посчитать_результат():
    # тут может быть баг из-за float point, но пока оставим
    global первое_число, операция, новый_ввод, точка_уже_была, память

    if операция is None:
        return

    try:
        второе_число = float(экран.get())
    except ValueError:
        messagebox.showerror("Ошибка", "Некорректное число")
        очистить_все()
        return

    результат = 0

    # ужасная конструкция if-ов, но работает
    if операция == '+':
        результат = первое_число + второе_число
    elif операция == '-':
        результат = первое_число - второе_число
    elif операция == '*':
        результат = первое_число * второе_число
    elif операция == '/':
        if второе_число == 0:
            messagebox.showerror("Ошибка", "На ноль делить нельзя!")
            очистить_все()
            return
        результат = первое_число / второе_число
    elif операция == '^':
        результат = первое_число ** второе_число
    elif операция == '%':
        # не уверен что правильно, пусть будет остаток от деления
        результат = первое_число % второе_число

    # округлим до 10 знаков чтобы не было длинного хвоста
    if isinstance(результат, float):
        результат = round(результат, 10)
        # уберем лишние нули в конце
        if результат == int(результат):
            результат = int(результат)

    экран.delete(0, tk.END)
    экран.insert(0, str(результат))

    # сбрасываем флаги
    операция = None
    новый_ввод = True
    точка_уже_была = False
    статус_бар.config(text="Готово")


def очистить_все():
    # полная очистка всего и вся
    global первое_число, операция, новый_ввод, точка_уже_была
    экран.delete(0, tk.END)
    первое_число = 0
    операция = None
    новый_ввод = True
    точка_уже_была = False
    статус_бар.config(text="Очищено")


def удалить_последний():
    # эмуляция кнопки backspace
    текущий = экран.get()
    if текущий:
        if текущий[-1] == '.':
            global точка_уже_была
            точка_уже_была = False
        экран.delete(len(текущий) - 1, tk.END)


def корень_квадратный():
    # добавил для удобства, раз уж решил сделать нормальный калькулятор
    try:
        число = float(экран.get())
        if число < 0:
            messagebox.showerror("Ошибка", "Корень из отрицательного числа? Серьезно?")
            return
        результат = math.sqrt(число)
        очистить_все()
        экран.insert(0, str(round(результат, 8)))
        статус_бар.config(text="Квадратный корень")
    except:
        messagebox.showerror("Ошибка", "Чего-то не то")


def сделать_обратным():
    # 1/x
    try:
        число = float(экран.get())
        if число == 0:
            messagebox.showerror("Ошибка", "Обратное к нулю? Хитрец...")
            return
        результат = 1 / число
        очистить_все()
        экран.insert(0, str(round(результат, 8)))
    except:
        pass


def сменить_знак():
    # плюс/минус
    try:
        текущий = экран.get()
        if текущий:
            число = float(текущий)
            число = -число
            экран.delete(0, tk.END)
            экран.insert(0, str(число))
    except:
        pass


# Создаём главное окно
окно = tk.Tk()
окно.title("Калькулятор")
окно.geometry("320x450")
окно.resizable(False, False)
окно.configure(bg='#2c3e50')

# Поле для ввода - растянем по ширине
экран = tk.Entry(окно, font=("Arial", 24), justify="right", bd=10, relief=tk.RIDGE, bg='#ecf0f1')
экран.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="ew")

# Статус бар для информации
статус_бар = tk.Label(окно, text="Готов к работе", bg='#34495e', fg='white', font=("Arial", 9))
статус_бар.grid(row=1, column=0, columnspan=4, sticky="ew", padx=5)

# Стили для кнопок
стиль_цифр = {'bg': '#3498db', 'fg': 'white', 'font': ("Arial", 14, "bold"), 'height': 2, 'width': 5}
стиль_операций = {'bg': '#e67e22', 'fg': 'white', 'font': ("Arial", 14, "bold"), 'height': 2, 'width': 5}
стиль_спец = {'bg': '#95a5a6', 'fg': 'black', 'font': ("Arial", 12), 'height': 2, 'width': 5}

# Первый ряд кнопок (спец функции)
кнопка_ac = tk.Button(окно, text="AC", command=очистить_все, **стиль_спец)
кнопка_ac.grid(row=2, column=0, padx=2, pady=2)

кнопка_плюс_минус = tk.Button(окно, text="±", command=сменить_знак, **стиль_спец)
кнопка_плюс_минус.grid(row=2, column=1, padx=2, pady=2)

кнопка_процент = tk.Button(окно, text="%", command=lambda: нажать_операцию('%'), **стиль_спец)
кнопка_процент.grid(row=2, column=2, padx=2, pady=2)

кнопка_деление = tk.Button(окно, text="÷", command=lambda: нажать_операцию('/'), **стиль_операций)
кнопка_деление.grid(row=2, column=3, padx=2, pady=2)

# Второй ряд
for i, цифра in enumerate([7, 8, 9]):
    кнопка = tk.Button(окно, text=str(цифра), command=lambda x=цифра: нажать_цифру(str(x)), **стиль_цифр)
    кнопка.grid(row=3, column=i, padx=2, pady=2)

кнопка_умножение = tk.Button(окно, text="×", command=lambda: нажать_операцию('*'), **стиль_операций)
кнопка_умножение.grid(row=3, column=3, padx=2, pady=2)

# Третий ряд
for i, цифра in enumerate([4, 5, 6]):
    кнопка = tk.Button(окно, text=str(цифра), command=lambda x=цифра: нажать_цифру(str(x)), **стиль_цифр)
    кнопка.grid(row=4, column=i, padx=2, pady=2)

кнопка_вычитание = tk.Button(окно, text="-", command=lambda: нажать_операцию('-'), **стиль_операций)
кнопка_вычитание.grid(row=4, column=3, padx=2, pady=2)

# Четвёртый ряд
for i, цифра in enumerate([1, 2, 3]):
    кнопка = tk.Button(окно, text=str(цифра), command=lambda x=цифра: нажать_цифру(str(x)), **стиль_цифр)
    кнопка.grid(row=5, column=i, padx=2, pady=2)

кнопка_сложение = tk.Button(окно, text="+", command=lambda: нажать_операцию('+'), **стиль_операций)
кнопка_сложение.grid(row=5, column=3, padx=2, pady=2)

# Пятый ряд (ноль, точка, равно и доп функции)
кнопка_0 = tk.Button(окно, text="0", command=lambda: нажать_цифру('0'), **стиль_цифр)
кнопка_0.grid(row=6, column=0, padx=2, pady=2)

кнопка_точка = tk.Button(окно, text=".", command=lambda: нажать_цифру('.'), **стиль_цифр)
кнопка_точка.grid(row=6, column=1, padx=2, pady=2)

кнопка_равно = tk.Button(окно, text="=", command=посчитать_результат, bg='#27ae60', fg='white',
                         font=("Arial", 14, "bold"), height=2, width=5)
кнопка_равно.grid(row=6, column=2, padx=2, pady=2)

кнопка_backspace = tk.Button(окно, text="⌫", command=удалить_последний, **стиль_спец)
кнопка_backspace.grid(row=6, column=3, padx=2, pady=2)

# Добавим ещё пару функций на отдельные кнопки (можно вынести куда-то, но пусть будут)
кнопка_корень = tk.Button(окно, text="√", command=корень_квадратный, bg='#8e44ad', fg='white', font=("Arial", 12),
                          height=1, width=5)
кнопка_корень.grid(row=7, column=0, padx=2, pady=2)

кнопка_обратное = tk.Button(окно, text="1/x", command=сделать_обратным, bg='#8e44ad', fg='white', font=("Arial", 12),
                            height=1, width=5)
кнопка_обратное.grid(row=7, column=1, padx=2, pady=2)

кнопка_степень = tk.Button(окно, text="xʸ", command=lambda: нажать_операцию('^'), bg='#8e44ad', fg='white',
                           font=("Arial", 12), height=1, width=5)
кнопка_степень.grid(row=7, column=2, padx=2, pady=2)

# место под будущие фичи (заглушка)
кнопка_пусто = tk.Button(окно, text="?", state="disabled", bg='#2c3e50', height=1, width=5)
кнопка_пусто.grid(row=7, column=3, padx=2, pady=2)

# Настройка растягивания колонок
for i in range(4):
    окно.columnconfigure(i, weight=1)


# Костыль для обработки клавиатуры (ну мало ли)
def клавиатура_вниз(event):
    if event.char.isdigit():
        нажать_цифру(event.char)
    elif event.char in '+-*/%':
        if event.char == '/':
            нажать_операцию('/')
        elif event.char == '*':
            нажать_операцию('*')
        elif event.char == '+':
            нажать_операцию('+')
        elif event.char == '-':
            нажать_операцию('-')
    elif event.keysym == 'Return':
        посчитать_результат()
    elif event.keysym == 'Escape':
        очистить_все()
    elif event.keysym == 'BackSpace':
        удалить_последний()


окно.bind('<Key>', клавиатура_вниз)

#главный цикл
if __name__ == "__main__":
    окно.mainloop()