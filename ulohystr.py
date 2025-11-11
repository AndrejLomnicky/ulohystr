# ============================================================================
# CVIČENIA NA PRECVIČENIE STRINGOV V PYTHONE
# ============================================================================

# ============================================================================
# PRÍKLAD 1: Základné operácie so stringmi
# ============================================================================
"""
Vytvorte string s vašim menom a priezviskom.
Vypíšte ho veľkými písmenami, malými písmenami a s prvým veľkým písmenom.
"""

# Vaše riešenie:
meno = "Andrej Lomnicky"
print(meno.upper())
print(meno.lower())
print(meno.title())


# ============================================================================
# PRÍKLAD 2: Zisťovanie dĺžky a počítanie znakov
# ============================================================================
"""
Máte vetu: "Python je skvelý programovací jazyk"
Zistite dĺžku vety a koľkokrát sa v nej vyskytuje písmeno 'a'.
Výsledky vypíšte vo formáte: "Dĺžka: X, Počet 'a': Y"
"""

# Vaše riešenie:
veta = "Python je skvelý programovací jazyk"
x = len(veta)
y = veta.count('a')
print("Dlzka:",x,"Pocet a:",y)


# ============================================================================
# PRÍKLAD 3: Hľadanie a nahrádzanie
# ============================================================================
"""
Máte string: "Učím sa Java. Java je záživná."
Nahraďte všetky výskyty "Java" slovom "Python".
Vypíšte pôvodný aj nový text.
"""

# Vaše riešenie:
text = "Učím sa Java. Java je záživná."
novy_text = text.replace("Java", "Python")
print("Povodny text:", text)
print("Novy text:", novy_text)



# ============================================================================
# PRÍKLAD 4: Rozdeľovanie stringov
# ============================================================================
"""
Máte email: "jan.novak@example.com"
Rozdeľte ho na používateľské meno a doménu pomocou split().
Vypíšte vo formáte: "Používateľ: XXX, Doména: YYY"
"""

# Vaše riešenie:
email = "jan.novak@example.com"
meno = email.split("@")[0]
domena = email.split("@")[1]
print("Pouzivatel:", meno, "Domena:", domena)



# ============================================================================
# PRÍKLAD 5: Práca s medzerami
# ============================================================================
"""
Máte string: "   Python   "
Odstráňte medzery na začiatku, na konci a na oboch stranách.
Vypíšte všetky tri varianty (každú v apostrofoch aby boli vidieť medzery).
"""

# Vaše riešenie:
text = "   Python   "
lava = text.lstrip()
prava = text.strip()
oba = text.strip()
print("Lava:", "'" + lava + "'")
print("Prava:", "' " + prava + "'")
print("Oba:", "'" + oba + "'")


# ============================================================================
# PRÍKLAD 6: Overovanie obsahu stringu
# ============================================================================
"""
Napíšte program, ktorý overí, či string obsahuje iba číslice.
Otestujte na týchto stringoch: "12345", "123abc", "3.14"
Pre každý vypíšte, či je číselný alebo nie.
"""

# Vaše riešenie:
test1 = "12345"
test2 = "123abc"
test3 = "3.14"
string = [test1, test2, test3]
for s in string:
    if s.isdigit():
        print(f"'{s}' je ciselny.")
    else:
        print(f"'{s}' nie je ciselny.")

# ============================================================================
# PRÍKLAD 7: Spájanie stringov
# ============================================================================
"""
Máte zoznam slov: ["Python", "je", "super"]
Spojte ich do jednej vety pomocou join() (oddelené medzerami).
Bonus: Spojte ich aj pomocou pomlčky "-".
"""

# Vaše riešenie:
slova = ["Python", "je", "super"]
print(" ".join(slova))
print("-".join(slova))



# ============================================================================
# PRÍKLAD 8: Hľadanie pozície podreťazca
# ============================================================================
"""
V stringu "Programovanie v Pythone je zábavné"
Nájdite pozíciu slova "Python" pomocou find() a index().
Vypíšte obe pozície.
Bonus: Skúste nájsť slovo "Java" pomocou find() - čo sa stane?
"""

# Vaše riešenie:
text = "Programovanie v Pythone je zábavné"
poyicia_f = text.find("Python")
pozicia_i = text.index("Python")
print("Pozicia find():", poyicia_f)
print("Pozicia index():", pozicia_i)
pozicia_java = text.find("Java")
print("Pozicia Java find():", pozicia_java)



# ============================================================================
# PRÍKLAD 9: Kontrola začiatku a konca stringu
# ============================================================================
"""
Máte názov súboru: "dokument.pdf"
Skontrolujte, či sa končí príponou .pdf.
Skontrolujte, či sa začína slovom "dokument".
Vypíšte výsledky oboch kontrol.
"""

# Vaše riešenie:
nazov = "dokument.pdf"
print("Konci na .pdf:", nazov.endswith(".pdf"))
print("Zacina na dokument:", nazov.startswith("dokument"))



# ============================================================================
# PRÍKLAD 10: Formátovanie stringov
# ============================================================================
"""
Vytvorte vizitku s týmito údajmi:
Meno: "Anna Kováčová", Vek: 25, Mesto: "Bratislava"

Použijte f-stringy na vytvorenie pekne formátovaného výstupu.
Vizitka by mala vyzerať takto:

========================================
Meno: Anna Kováčová
Vek: 25 rokov
Mesto: Bratislava
========================================
"""

# Vaše riešenie:
meno = "Anna Kováčová"
vek = 25
mesto = "Bratislava"
print("="*40)
print(f"Meno: {meno}")
print(f"Vek: {vek} rokov")
print(f"Mesto: {mesto}")
print("="*40)



# ============================================================================
# KONIEC CVIČENÍ
# ============================================================================
print("\n" + "="*50)
print("Všetky cvičenia dokončené!")
print("="*50)