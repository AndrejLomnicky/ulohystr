#paradigma=spôsob pisania kodu
#ako vytvorit funkciu faktoriál
def faktorial(n):
    vysledok = 1
    for i in range(2,n+1):
        vysledok*=i
    return vysledok

#funkcia ako vypocitame kombinacne cislo
def kombCislo(n,k):
    return faktorial(n)//(faktorial(n-k)*faktorial(k))

#funkcia pascalov trojuholnik
def pastroj(velkost):
    for riadok in range(0,velkost):
        for cislo in range(0,riadok+1):
            print(kombCislo(riadok,cislo))
















