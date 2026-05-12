import math
import tkinter as tk
from tkinter import ttk, messagebox


# ----------------- i18n -----------------
LANG_RU = "ru"
LANG_DE = "de"
current_lang = LANG_RU  # по умолчанию русский

TR = {
    "title": {
        LANG_RU: "Расчет параметров привода (по Excel)",
        LANG_DE: "Antriebsparameter berechnen (nach Excel)",
    },
    "frame1": {
        LANG_RU: "Расчет P2000 по измеренной и нужной скорости",
        LANG_DE: "P2000-Berechnung anhand gemessener und gewünschter Geschwindigkeit",
    },
    "frame2": {
        LANG_RU: "Расчет по скорости линии и диаметру колеса",
        LANG_DE: "Berechnung nach Liniengeschwindigkeit und Raddurchmesser",
    },
    "lbl_p2000_current": {
        LANG_RU: "P2000 (текущее), rpm:",
        LANG_DE: "P2000 (aktuell), rpm:",
    },
    "lbl_v_measured": {
        LANG_RU: "Измеренная скорость, m/min или rpm:",
        LANG_DE: "Gemessene Geschwindigkeit, m/min oder rpm:",
    },
    "lbl_v_required": {
        LANG_RU: "Нужная скорость, m/min или rpm:",
        LANG_DE: "Gewünschte Geschwindigkeit, m/min oder rpm:",
    },
    "lbl_p2000_new": {
        LANG_RU: "P2000 (новое), rpm:",
        LANG_DE: "P2000 (neu), rpm:",
    },
    "lbl_p1082": {
        LANG_RU: "p1082 (+10%), rpm:",
        LANG_DE: "p1082 (+10%), rpm:",
    },
    "lbl_line_speed": {
        LANG_RU: "Скорость линии, m/min:",
        LANG_DE: "Liniengeschwindigkeit, m/min:",
    },
    "lbl_wheel_diameter": {
        LANG_RU: "Диаметр колеса, мм:",
        LANG_DE: "Raddurchmesser, mm:",
    },
    "lbl_wheel_rpm": {
        LANG_RU: "Обороты колеса, об/мин:",
        LANG_DE: "Raddrehzahl, U/min:",
    },
    "lbl_gear_ratio": {
        LANG_RU: "Передаточное число коробки, i:",
        LANG_DE: "Getriebeübersetzung, i:",
    },
    "lbl_p2000_with_gear": {
        LANG_RU: "С учетом коробки (P2000), rpm:",
        LANG_DE: "Mit Getriebe (P2000), rpm:",
    },
    "btn_calc": {
        LANG_RU: "Рассчитать",
        LANG_DE: "Berechnen",
    },
    "btn_lang": {
        LANG_RU: "DE",
        LANG_DE: "RU",
    },
    "err_title": {
        LANG_RU: "Ошибка ввода",
        LANG_DE: "Eingabefehler",
    },
    "err_text": {
        LANG_RU: (
            "Проверьте, что все входные значения заполнены и являются числами.\n"
            "Можно использовать точку или запятую как разделитель."
        ),
        LANG_DE: (
            "Bitte prüfen Sie, dass alle Eingabewerte ausgefüllt sind und Zahlen sind.\n"
            "Als Dezimaltrennzeichen kann Punkt oder Komma verwendet werden."
        ),
    },
}


def tr(key: str) -> str:
    return TR[key][current_lang]


# ----------------- logic -----------------
def to_float(value: str) -> float:
    """
    Преобразование строки в число с поддержкой запятой.
    Пустая строка считается ошибкой.
    """
    value = value.strip().replace(",", ".")
    return float(value)


def calculate():
    try:
        # Входные данные (как в файле Excel)
        p2000_current = to_float(entry_p2000_current.get())   # C4
        v_measured = to_float(entry_v_measured.get())         # C5
        v_required = to_float(entry_v_required.get())         # C6

        line_speed = to_float(entry_line_speed.get())         # C13
        wheel_diameter = to_float(entry_wheel_diameter.get()) # C14 (мм)
        gear_ratio = to_float(entry_gear_ratio.get())         # C17

        # 1) P2000 (neu) = (C4 / C5) * C6
        p2000_new = (p2000_current / v_measured) * v_required

        # 2) p1082 (+10%) = ROUND(ROUND(C7,1) + (ROUND(C7,1)/10), 1)
        tmp = round(p2000_new, 1)
        p1082 = round(tmp + tmp / 10.0, 1)

        # 3) Обороты колеса: C15 = ROUND( C13 / (3.1415 * C14 / 1000), 2)
        wheel_rpm = round(line_speed / (3.1415 * wheel_diameter / 1000.0), 2)

        # 4) С учетом коробки (P2000): C18 = ROUND( C15 * C17, 2 )
        p2000_with_gear = round(wheel_rpm * gear_ratio, 2)

        # Вывод результатов в поля (как текст)
        var_p2000_new.set(f"{p2000_new:.2f}")
        var_p1082.set(f"{p1082:.1f}")
        var_wheel_rpm.set(f"{wheel_rpm:.2f}")
        var_p2000_with_gear.set(f"{p2000_with_gear:.2f}")

    except ValueError:
        messagebox.showerror(tr("err_title"), tr("err_text"))


def apply_language():
    root.title(tr("title"))
    frame1.configure(text=tr("frame1"))
    frame2.configure(text=tr("frame2"))

    lbl_p2000_current.configure(text=tr("lbl_p2000_current"))
    lbl_v_measured.configure(text=tr("lbl_v_measured"))
    lbl_v_required.configure(text=tr("lbl_v_required"))
    lbl_p2000_new.configure(text=tr("lbl_p2000_new"))
    lbl_p1082.configure(text=tr("lbl_p1082"))

    lbl_line_speed.configure(text=tr("lbl_line_speed"))
    lbl_wheel_diameter.configure(text=tr("lbl_wheel_diameter"))
    lbl_wheel_rpm.configure(text=tr("lbl_wheel_rpm"))
    lbl_gear_ratio.configure(text=tr("lbl_gear_ratio"))
    lbl_p2000_with_gear.configure(text=tr("lbl_p2000_with_gear"))

    btn_calc.configure(text=tr("btn_calc"))
    btn_lang.configure(text=tr("btn_lang"))


def toggle_language():
    global current_lang
    current_lang = LANG_DE if current_lang == LANG_RU else LANG_RU
    apply_language()


# ----------------- UI -----------------
root = tk.Tk()
root.title(tr("title"))

# Используем сетку с отступами
pad_x = 5
pad_y = 3

# ====== Блок 1. P2000 и скорости ======
frame1 = ttk.LabelFrame(root, text=tr("frame1"))
frame1.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

# P2000 (aktuell)
lbl_p2000_current = ttk.Label(frame1, text=tr("lbl_p2000_current"))
lbl_p2000_current.grid(row=0, column=0, padx=pad_x, pady=pad_y, sticky="e")
entry_p2000_current = ttk.Entry(frame1, width=15)
entry_p2000_current.grid(row=0, column=1, padx=pad_x, pady=pad_y, sticky="w")
entry_p2000_current.insert(0, "1400")  # значение из Excel C4

# Измеренная скорость
lbl_v_measured = ttk.Label(frame1, text=tr("lbl_v_measured"))
lbl_v_measured.grid(row=1, column=0, padx=pad_x, pady=pad_y, sticky="e")
entry_v_measured = ttk.Entry(frame1, width=15)
entry_v_measured.grid(row=1, column=1, padx=pad_x, pady=pad_y, sticky="w")
entry_v_measured.insert(0, "198")  # C5

# Нужная скорость
lbl_v_required = ttk.Label(frame1, text=tr("lbl_v_required"))
lbl_v_required.grid(row=2, column=0, padx=pad_x, pady=pad_y, sticky="e")
entry_v_required = ttk.Entry(frame1, width=15)
entry_v_required.grid(row=2, column=1, padx=pad_x, pady=pad_y, sticky="w")
entry_v_required.insert(0, "198")  # C6

# P2000 (neu)
lbl_p2000_new = ttk.Label(frame1, text=tr("lbl_p2000_new"))
lbl_p2000_new.grid(row=3, column=0, padx=pad_x, pady=pad_y, sticky="e")
var_p2000_new = tk.StringVar()
entry_p2000_new = ttk.Entry(frame1, textvariable=var_p2000_new, width=15, state="readonly")
entry_p2000_new.grid(row=3, column=1, padx=pad_x, pady=pad_y, sticky="w")

# p1082 (+10%)
lbl_p1082 = ttk.Label(frame1, text=tr("lbl_p1082"))
lbl_p1082.grid(row=4, column=0, padx=pad_x, pady=pad_y, sticky="e")
var_p1082 = tk.StringVar()
entry_p1082 = ttk.Entry(frame1, textvariable=var_p1082, width=15, state="readonly")
entry_p1082.grid(row=4, column=1, padx=pad_x, pady=pad_y, sticky="w")

# ====== Блок 2. Скорость линии, колесо и коробка ======
frame2 = ttk.LabelFrame(root, text=tr("frame2"))
frame2.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

# Скорость линии
lbl_line_speed = ttk.Label(frame2, text=tr("lbl_line_speed"))
lbl_line_speed.grid(row=0, column=0, padx=pad_x, pady=pad_y, sticky="e")
entry_line_speed = ttk.Entry(frame2, width=15)
entry_line_speed.grid(row=0, column=1, padx=pad_x, pady=pad_y, sticky="w")
entry_line_speed.insert(0, "500")  # C13

# Диаметр колеса
lbl_wheel_diameter = ttk.Label(frame2, text=tr("lbl_wheel_diameter"))
lbl_wheel_diameter.grid(row=1, column=0, padx=pad_x, pady=pad_y, sticky="e")
entry_wheel_diameter = ttk.Entry(frame2, width=15)
entry_wheel_diameter.grid(row=1, column=1, padx=pad_x, pady=pad_y, sticky="w")
entry_wheel_diameter.insert(0, "800")  # C14

# Обороты колеса (результат)
lbl_wheel_rpm = ttk.Label(frame2, text=tr("lbl_wheel_rpm"))
lbl_wheel_rpm.grid(row=2, column=0, padx=pad_x, pady=pad_y, sticky="e")
var_wheel_rpm = tk.StringVar()
entry_wheel_rpm = ttk.Entry(frame2, textvariable=var_wheel_rpm, width=15, state="readonly")
entry_wheel_rpm.grid(row=2, column=1, padx=pad_x, pady=pad_y, sticky="w")

# Передаточное число
lbl_gear_ratio = ttk.Label(frame2, text=tr("lbl_gear_ratio"))
lbl_gear_ratio.grid(row=3, column=0, padx=pad_x, pady=pad_y, sticky="e")
entry_gear_ratio = ttk.Entry(frame2, width=15)
entry_gear_ratio.grid(row=3, column=1, padx=pad_x, pady=pad_y, sticky="w")
entry_gear_ratio.insert(0, "16.61")  # C17

# P2000 с учетом коробки
lbl_p2000_with_gear = ttk.Label(frame2, text=tr("lbl_p2000_with_gear"))
lbl_p2000_with_gear.grid(row=4, column=0, padx=pad_x, pady=pad_y, sticky="e")
var_p2000_with_gear = tk.StringVar()
entry_p2000_with_gear = ttk.Entry(frame2, textvariable=var_p2000_with_gear, width=15, state="readonly")
entry_p2000_with_gear.grid(row=4, column=1, padx=pad_x, pady=pad_y, sticky="w")

# ====== Кнопки: "Рассчитать" + переключение языка ======
btns = ttk.Frame(root)
btns.grid(row=2, column=0, padx=10, pady=(0, 10), sticky="w")

btn_calc = ttk.Button(btns, text=tr("btn_calc"), command=calculate)
btn_calc.grid(row=0, column=0, padx=(0, 8))

# Кнопка смены языка рядом с "Рассчитать"
btn_lang = ttk.Button(btns, text=tr("btn_lang"), width=6, command=toggle_language)
btn_lang.grid(row=0, column=1)

# Применить язык при старте (на случай будущих изменений)
apply_language()

# Запуск цикла приложения
root.mainloop()
