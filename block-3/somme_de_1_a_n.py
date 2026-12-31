#somme de 1 à N
N = int(input("Enter N: "))
compteur = 1 
somme = 0
while compteur <= N:
    somme = somme + compteur
    compteur += 1
print("somme: ", somme)