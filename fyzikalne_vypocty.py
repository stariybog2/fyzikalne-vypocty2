import math
import random
import tkinter as tk
from statistics import mean
from tkinter import ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


POCET_HODNOT = 50


def vypocitaj_vykon(praca, cas):
    return praca / cas


def vygeneruj_vstupne_hodnoty():
    return [random.randint(50, 500) for _ in range(POCET_HODNOT)]


def main():
    vstupne_hodnoty = vygeneruj_vstupne_hodnoty()

    okno = tk.Tk()
    okno.title("Fyzikálne výpočty – výpočet výkonu")
    okno.geometry("1050x800")
    okno.minsize(850, 680)

    styl = ttk.Style()
    styl.configure("Nadpis.TLabel", font=("Segoe UI", 19, "bold"))
    styl.configure("Podnadpis.TLabel", font=("Segoe UI", 10))
    styl.configure("Statistika.TLabel", font=("Segoe UI", 10, "bold"))
    styl.configure("Treeview", rowheight=23)

    hlavny_ram = ttk.Frame(okno, padding=14)
    hlavny_ram.pack(fill="both", expand=True)

    ttk.Label(
        hlavny_ram,
        text="Výpočet výkonu",
        style="Nadpis.TLabel"
    ).pack(anchor="w")
    ttk.Label(
        hlavny_ram,
        text="Vzorec: P = W / t     |     W – práca (J), t – čas (s), P – výkon (W)",
        style="Podnadpis.TLabel"
    ).pack(anchor="w", pady=(2, 10))

    ram_statistiky = ttk.LabelFrame(hlavny_ram, text="Spracovanie poľa 50 hodnôt", padding=10)
    ram_statistiky.pack(fill="x", pady=(0, 10))

    statistika = tk.StringVar()
    priemerny_vykon = tk.StringVar()

    ttk.Label(
        ram_statistiky,
        textvariable=statistika,
        style="Statistika.TLabel"
    ).pack(anchor="w")
    ttk.Label(
        ram_statistiky,
        textvariable=priemerny_vykon
    ).pack(anchor="w", pady=(4, 0))

    ovladanie = ttk.LabelFrame(hlavny_ram, text="Výpočet", padding=10)
    ovladanie.pack(fill="x", pady=(0, 10))

    ttk.Label(ovladanie, text="Čas t (s):").grid(row=0, column=0, sticky="w")
    vstup_cas = ttk.Entry(ovladanie, width=12)
    vstup_cas.grid(row=1, column=0, sticky="w", padx=(0, 8))
    vstup_cas.insert(0, "5")

    sprava = tk.StringVar(value="Zadajte čas a stlačte Vypočítať.")

    fig = Figure(figsize=(8, 3.1), dpi=100)
    graf = fig.add_subplot(111)
    graf_vykon = graf.twinx()
    platno = FigureCanvasTkAgg(fig, master=hlavny_ram)
    platno.get_tk_widget().pack(fill="both", expand=True, pady=(0, 8))

    ram_tabulky = ttk.LabelFrame(hlavny_ram, text="Všetkých 50 vstupných hodnôt a vypočítaný výkon", padding=8)
    ram_tabulky.pack(fill="both", expand=True)

    hlavicka_tabulky = ttk.Frame(ram_tabulky)
    hlavicka_tabulky.pack(fill="x", pady=(0, 6))
    ttk.Label(hlavicka_tabulky, text="Zobraziť hodnoty:").pack(side="left")

    sposob_zoradenia = tk.StringVar(value="Pôvodné poradie")
    vyber_zoradenia = ttk.Combobox(
        hlavicka_tabulky,
        textvariable=sposob_zoradenia,
        values=("Pôvodné poradie", "Vzostupne", "Zostupne"),
        state="readonly",
        width=20
    )
    vyber_zoradenia.pack(side="left", padx=(8, 0))

    stlpce = ("poradie", "praca", "vykon")
    tabulka = ttk.Treeview(
        ram_tabulky,
        columns=stlpce,
        show="headings",
        height=8
    )
    tabulka.heading("poradie", text="Poradie")
    tabulka.heading("praca", text="Práca W (J)")
    tabulka.heading("vykon", text="Výkon P (W)")
    tabulka.column("poradie", width=100, anchor="center")
    tabulka.column("praca", width=180, anchor="center")
    tabulka.column("vykon", width=180, anchor="center")

    posuvnik = ttk.Scrollbar(ram_tabulky, orient="vertical", command=tabulka.yview)
    tabulka.configure(yscrollcommand=posuvnik.set)
    tabulka.pack(side="left", fill="both", expand=True)
    posuvnik.pack(side="right", fill="y")

    def ziskaj_cas():
        try:
            cas = float(vstup_cas.get().replace(",", "."))
        except ValueError:
            raise ValueError("Zadajte platné číslo pre čas.")

        if not math.isfinite(cas) or cas <= 0:
            raise ValueError("Čas musí byť konečné číslo väčšie ako 0.")

        return cas

    def zoradene_hodnoty():
        if sposob_zoradenia.get() == "Vzostupne":
            return sorted(vstupne_hodnoty)
        if sposob_zoradenia.get() == "Zostupne":
            return sorted(vstupne_hodnoty, reverse=True)
        return list(vstupne_hodnoty)

    def obnov_tabulku(cas):
        for riadok in tabulka.get_children():
            tabulka.delete(riadok)

        hodnoty = zoradene_hodnoty()
        for poradie, praca in enumerate(hodnoty, start=1):
            vykon = vypocitaj_vykon(praca, cas)
            tabulka.insert(
                "",
                "end",
                values=(poradie, praca, f"{vykon:.2f}")
            )

    def obnov_graf(cas):
        hodnoty = zoradene_hodnoty()
        vykony = [vypocitaj_vykon(praca, cas) for praca in hodnoty]
        poradie = range(1, len(hodnoty) + 1)

        graf.clear()
        graf_vykon.clear()
        ciara_prace, = graf.plot(
            poradie,
            hodnoty,
            marker="o",
            markersize=3,
            linewidth=1.7,
            label="Práca W (J)"
        )
        ciara_vykonu, = graf_vykon.plot(
            poradie,
            vykony,
            marker=".",
            markersize=4,
            linewidth=1.7,
            label="Výkon P (W)"
        )

        graf.set_title("Porovnanie pôvodných a vypočítaných hodnôt")
        graf.set_xlabel("Poradie hodnoty")
        graf.set_ylabel("Práca W (J)")
        graf_vykon.set_ylabel("Výkon P (W)")
        graf.grid(alpha=0.25)
        graf.legend(
            [ciara_prace, ciara_vykonu],
            [ciara_prace.get_label(), ciara_vykonu.get_label()],
            loc="upper left"
        )
        fig.tight_layout()
        platno.draw_idle()

    def obnov_statistiku(cas):
        priemer = mean(vstupne_hodnoty)
        minimum = min(vstupne_hodnoty)
        maximum = max(vstupne_hodnoty)
        statistika.set(
            f"Počet: {len(vstupne_hodnoty)}    |    Priemer: {priemer:.2f} J"
            f"    |    Minimum: {minimum} J    |    Maximum: {maximum} J"
        )
        priemerny_vykon.set(
            f"Výkon vypočítaný z priemernej práce pri čase {cas:g} s: "
            f"{vypocitaj_vykon(priemer, cas):.2f} W"
        )

    def vypocitaj(event=None):
        try:
            cas = ziskaj_cas()
        except ValueError as chyba:
            sprava.set(str(chyba))
            return

        obnov_statistiku(cas)
        obnov_tabulku(cas)
        obnov_graf(cas)
        sprava.set(f"Výkon bol vypočítaný pre všetkých {POCET_HODNOT} hodnôt pri čase {cas:g} s.")

    def vygeneruj_nove_hodnoty():
        nonlocal vstupne_hodnoty
        vstupne_hodnoty = vygeneruj_vstupne_hodnoty()
        vypocitaj()
        if "platné číslo" in sprava.get() or "väčšie ako 0" in sprava.get():
            vstup_cas.delete(0, "end")
            vstup_cas.insert(0, "5")
            vypocitaj()
        sprava.set("Vygenerovalo sa nové pole 50 náhodných hodnôt a všetky údaje sa aktualizovali.")

    tlacidla = ttk.Frame(ovladanie)
    tlacidla.grid(row=1, column=1, sticky="w")
    ttk.Button(tlacidla, text="Vypočítať", command=vypocitaj).pack(side="left", padx=(0, 8))
    ttk.Button(
        tlacidla,
        text="Vygenerovať nových 50 hodnôt",
        command=vygeneruj_nove_hodnoty
    ).pack(side="left")

    ttk.Label(ovladanie, textvariable=sprava).grid(
        row=2,
        column=0,
        columnspan=3,
        sticky="w",
        pady=(8, 0)
    )

    vyber_zoradenia.bind("<<ComboboxSelected>>", vypocitaj)
    okno.bind("<Return>", vypocitaj)

    vypocitaj()
    vstup_cas.focus_set()
    okno.mainloop()


if __name__ == "__main__":
    main()
