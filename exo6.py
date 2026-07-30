
#Exercice 6

#Calculer la somme des nombres de 1 à N.

N = int(input("Entrer un nombre N : "))
somme = 0
for i in range(1, N+1):
    somme += i
print("La somme des nombres de 1 à", N, "est :", somme)