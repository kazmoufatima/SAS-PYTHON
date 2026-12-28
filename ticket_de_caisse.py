#ticket de caisse
article= input("entrer le nom de l'article : ")
prix= float(input("entrer le prix de l'article : "))
quantité= int(input("entrer la quantité: "))
remise= float(input("entrer la remise(%): "))
total=prix*quantité
montant_remise=(total*10/100)
total_final = total - montant_remise

print(f"article: {article}")
print(f"remise:({montant_remise: {montant_remise:.2f}})")
print(f"Total à payer: {total_final:.2f}")

