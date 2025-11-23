import tkinter as tk
from tkinter import ttk, messagebox
import turtle
import math

from kdz_kaloria import (
    kdz_terv_osszeallit,
    kdz_terv_szoveg,
    sajtburger_kcal,
)


class kdz_KaloriaApp:

    def __init__(self, root):
        self.root = root
        self.root.title("KalóriaKalkulátor")
        self.cim_label = ttk.Label(
            root,
            text="Megéri burgert enni?",
            font=("Arial", 14, "bold"),
        )

        self.kaloria_label = ttk.Label(root, text="Elfogyasztott kalória (kcal):")
        self.kaloria_be = ttk.Entry(root)
        self.burger_label = ttk.Label(root, text="")

        self.szamol_gomb = ttk.Button(
            root,
            text="Számolás",
            command=self.kdz_szamol,
        )

        self.eredmeny_szoveg = tk.Text(root, height=12, width=55, state="disabled")

        self.canvas_turtle = tk.Canvas(root, width=200, height=200)
        self.canvas_turtle.grid(row=0, column=2, rowspan=4, padx=10, pady=10, sticky="ne")

        self.turtle_screen = turtle.TurtleScreen(self.canvas_turtle)
        self.turtle_screen.bgcolor("white")
        self.t = turtle.RawTurtle(self.turtle_screen)
        self.t.hideturtle()
        self.t.speed(0)
        self.kdz_burger_rajz()


        self.cim_label.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 0), sticky="w")
        self.kaloria_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.kaloria_be.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        self.burger_label.grid(row=2, column=0, columnspan=2, padx=10, pady=(0, 5), sticky="w")
        self.szamol_gomb.grid(row=3, column=0, columnspan=2, padx=10, pady=5)
        self.eredmeny_szoveg.grid(row=4, column=0, columnspan=2, padx=10, pady=5, sticky="nsew")

        root.columnconfigure(1, weight=1)
        root.rowconfigure(4, weight=1)

        root.bind("<Return>", self.kdz_enter_lenyomas)


    def kdz_burger_rajz(self):
        t = self.t
        t.clear()
        t.penup()
        t.goto(-60, -40)
        t.setheading(0)
        t.color("#f2c38b")
        t.pensize(4)
        t.pendown()
        for _ in range(2):
            t.forward(120)
            t.right(90)
            t.forward(20)
            t.right(90)
        t.penup()

        t.goto(-60, -20)
        t.setheading(0)
        t.color("#8b4513")
        t.pensize(4)
        t.pendown()
        for _ in range(2):
            t.forward(120)
            t.right(90)
            t.forward(14)
            t.right(90)
        t.penup()

        t.color("#f2c38b")
        t.pensize(4)
        t.goto(-60, -14)
        t.setheading(0)
        t.pendown()
        t.forward(120)
        t.penup()


        t.goto(60, -14)
        t.pendown()
        for fok in range(0, 181, 5):
            rad = math.radians(fok)
            x = 0 + 60 * math.cos(rad)
            y = -14 + 20 * math.sin(rad)
            t.goto(x, y)
        t.penup()

        t.hideturtle()


    def kdz_enter_lenyomas(self, event):
        self.kdz_szamol()

    def kdz_szamol(self):
        szoveg = self.kaloria_be.get().strip()
        if not szoveg:
            messagebox.showwarning("Hiba", "Kérlek adj meg egy kalória értéket pozitiv számmal!")
            return
        try:
            kaloria = float(szoveg.replace(",", "."))
            if kaloria <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Hiba",
                "Érvényes, pozitív számot adj meg!"
            )
            return

        terv = kdz_terv_osszeallit(kaloria)

        kiirando = (
            f"{kaloria:.0f} kcal elégetéséhez nagyjából ennyi mozgás kell:\n\n"
            "Edzéstípusok és szükséges percek:\n"
        )
        kiirando += kdz_terv_szoveg(terv)

        self.eredmeny_szoveg.configure(state="normal")
        self.eredmeny_szoveg.delete("1.0", tk.END)
        self.eredmeny_szoveg.insert(tk.END, kiirando)
        self.eredmeny_szoveg.configure(state="disabled")

        db = kaloria / sajtburger_kcal
        self.burger_label.config(
            text=(
                f"Egy mekis sajtburger kb. {sajtburger_kcal:.1f} kcal.\n"
                f"Ez kb. {db:.2f} db mekis sajtburgernek felel meg."
            )
        )

def main():
    root = tk.Tk()
    app = kdz_KaloriaApp(root)  # programnév: app
    root.mainloop()

if __name__ == "__main__":
    main()
