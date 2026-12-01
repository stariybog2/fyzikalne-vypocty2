# Fyzikálne výpočty -- výpočet výkonu

Jednoduchá desktopová aplikácia v Pythone na spracovanie poľa 50
náhodných hodnôt práce a výpočet výkonu podľa vzorca:

\[ P = `\frac{W}{t}`{=tex} \]

-   **W** -- práca v jouloch (J)
-   **t** -- čas v sekundách (s)
-   **P** -- výkon vo wattoch (W)

Aplikácia používa grafické rozhranie Tkinter a grafy vytvorené pomocou
Matplotlib.

## 1. Čo aplikácia dokáže

-   Automaticky vygeneruje 50 náhodných hodnôt práce v rozsahu 50 až 500
    J.
-   Vypočíta výkon pre každú hodnotu podľa zadaného času.
-   Zobrazí pôvodné aj vypočítané hodnoty v tabuľke.
-   Umožňuje zoradiť hodnoty v pôvodnom poradí, vzostupne alebo
    zostupne.
-   Vypočíta priemer, minimum a maximum vstupných hodnôt.
-   Zobrazí graf práce a výkonu.
-   Tlačidlom **Vygenerovať nových 50 hodnôt** vytvorí nové náhodné pole
    a aktualizuje tabuľku, štatistiku aj graf.
-   Kontroluje, či je zadaný čas platné číslo väčšie ako nula.

## 2. Čo potrebujete

Na spustenie zo zdrojového kódu:

-   Windows 10 alebo Windows 11
-   Python 3
-   PyCharm (nepovinné, ale odporúčané)
-   Knižnica Matplotlib

Tkinter je súčasťou bežnej inštalácie Pythonu pre Windows. Ak pri
spustení dostanete chybu týkajúcu sa `tkinter`, skontrolujte inštaláciu
Pythonu.

## 3. Otvorenie projektu

1.  Stiahnite alebo skopírujte súbor `fyzikalne_vypocty.py` do jednej
    zložky.
2.  Otvorte túto zložku v PyCharm.
3.  Otvorte terminál v PyCharm: **View → Tool Windows → Terminal**.
4.  Skontrolujte, že terminál pracuje v zložke, v ktorej sa nachádza
    súbor `fyzikalne_vypocty.py`.

Všetky nasledujúce príkazy zadávajte do terminálu, nie do okna editora
Pythonu.

## 4. Inštalácia potrebných knižníc

Odporúčaný príkaz pre Windows:

``` powershell
py -m pip install --upgrade pip
py -m pip install matplotlib
```

Ak príkaz `py` nefunguje, skúste namiesto neho použiť `python`:

``` powershell
python -m pip install --upgrade pip
python -m pip install matplotlib
```

## 5. Spustenie programu zo zdrojového kódu

V termináli v priečinku projektu zadajte:

``` powershell
py fyzikalne_vypocty.py
```

Ak príkaz `py` nefunguje:

``` powershell
python fyzikalne_vypocty.py
```

Program sa otvorí v samostatnom okne. Na ukončenie zatvorte okno
aplikácie.

## 6. Vytvorenie súboru EXE

Aby bolo možné spustiť aplikáciu na počítači so systémom Windows bez
samostatnej inštalácie Pythonu, možno vytvoriť spustiteľný súbor pomocou
PyInstaller.

### Krok 1 -- nainštalovanie PyInstaller

V termináli zadajte:

``` powershell
py -m pip install pyinstaller
```

### Krok 2 -- vytvorenie EXE

Uistite sa, že terminál je v priečinku so súborom
`fyzikalne_vypocty.py`. Potom zadajte celý príkaz:

``` powershell
py -m PyInstaller --noconfirm --clean --onefile --windowed --name fyzikalne_vypocty --collect-all matplotlib fyzikalne_vypocty.py
```

Ak používate príkaz `python` namiesto `py`, použite:

``` powershell
python -m PyInstaller --noconfirm --clean --onefile --windowed --name fyzikalne_vypocty --collect-all matplotlib fyzikalne_vypocty.py
```

Počkajte, kým sa vytváranie dokončí. Prvé vytvorenie môže trvať niekoľko
minút.

### Krok 3 -- kde nájdete EXE

Po úspešnom vytvorení sa v priečinku projektu objaví priečinok `dist`.

Výsledný súbor bude tu:

``` text
dist\fyzikalne_vypocty.exe
```

Spustite `fyzikalne_vypocty.exe` dvojklikom. Pred odovzdaním ho
otestujte aj po zatvorení PyCharm.

**Poznámka:** EXE vytvorené na Windows je určené pre Windows. Pri
prenose na iný počítač môže Windows Defender alebo SmartScreen zobraziť
upozornenie pri neznámej aplikácii. Súbor spúšťajte iba vtedy, ak
dôverujete jeho pôvodu.

## 7. Ako používať aplikáciu

1.  Po spustení aplikácia automaticky vytvorí 50 náhodných hodnôt práce.
2.  Do poľa **Čas t (s)** zadajte čas v sekundách.
3.  Stlačte **Vypočítať**. Aplikácia vypočíta výkon pre všetkých 50
    hodnôt.
4.  V rozbaľovacom zozname **Zobraziť hodnoty** vyberte pôvodné poradie,
    vzostupné alebo zostupné zoradenie.
5.  Stlačením **Vygenerovať nových 50 hodnôt** vytvoríte nový súbor
    hodnôt. Tabuľka, štatistika a graf sa aktualizujú.
6.  V tabuľke si môžete prezrieť každú vstupnú hodnotu a jej vypočítaný
    výkon.

Čas musí byť konečné kladné číslo. Nula, záporné čísla alebo neplatný
text nie sú povolené.

## 8. Nahratie projektu na GitHub

Ak už máte vytvorený prázdny repozitár na GitHube, otvorte terminál v
priečinku projektu a zadajte tieto príkazy. Nahraďte
`VAS_GITHUB_REPO_URL` adresou svojho repozitára:

``` powershell
git init
git add fyzikalne_vypocty.py README.md
git commit -m "Pridanie aplikacie Fyzikalne vypocty"
git branch -M main
git remote add origin VAS_GITHUB_REPO_URL
git push -u origin main
```

Príklad adresy repozitára má tvar:

``` text
https://github.com/VAŠE_MENO/NAZOV_REPOZITARA.git
```

Ak už máte v projekte nastavený vzdialený repozitár `origin`, príkaz
`git remote add origin ...` neopakujte. Ak Git ešte nie je
nainštalovaný, najprv ho nainštalujte a reštartujte terminál.

## 9. Čo odovzdať

Podľa zadania pripravte:

-   zdrojový súbor `fyzikalne_vypocty.py`,
-   súbor `README.md` s návodom,
-   vytvorený súbor `dist/fyzikalne_vypocty.exe`,
-   odkaz na GitHub repozitár, ktorý odovzdáte cez Moodle podľa pokynov
    vyučujúceho.

Ak vyučujúci požaduje odovzdať aj EXE, nahrajte ho do repozitára alebo
ho odovzdajte samostatne cez Moodle podľa jeho pokynov.

## 10. Riešenie častých problémov

### Príkaz `py` alebo `python` sa nenašiel

Skontrolujte, či je Python nainštalovaný a pridaný do systémovej
premennej PATH. Potom zatvorte a znovu otvorte terminál.

### Chyba `No module named matplotlib`

Nainštalujte Matplotlib:

``` powershell
py -m pip install matplotlib
```

### Program sa nespustí alebo sa okamžite ukončí

Spustite ho z terminálu:

``` powershell
py fyzikalne_vypocty.py
```

Chybové hlásenie sa zobrazí v termináli. Skontrolujte, či ste v správnom
priečinku a či sú nainštalované potrebné knižnice.

### EXE sa nevytvorí

Skontrolujte, či je nainštalovaný PyInstaller:

``` powershell
py -m pip install pyinstaller
```

Potom zopakujte príkaz na vytvorenie EXE uvedený v časti 6. Ak sa
zobrazí chyba, uložte alebo odfoťte celé chybové hlásenie.

------------------------------------------------------------------------

**Autor:** Artem Siliakov\
**Projekt:** Zadanie 2 -- Python
