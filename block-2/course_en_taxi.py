from matplotlib.pylab import f


prix= float(input("prix du compteur:"))
heure= int(input("entrer l'heure:"))
if heure <0 or prix<0 or heure>23:
    print("erreur: l'heure est négatif ou le prix invalide ")
else:
 if heure>= 20 or heure<6:
    total=prix*1.5
    print(f"À payer : {total:.2f}")
 else:
    print(f"À payer : {prix:.2f}")
