from funciones import *
num=int(input("Introduzca un número "))
num=7
def primo(num):
    p=0
    for c in range(2,num-1):
        if num%c==0:
            p=1
    if p==0:
        return " es primo"
    else:
        return " no es primo"

print(num, primo(num))