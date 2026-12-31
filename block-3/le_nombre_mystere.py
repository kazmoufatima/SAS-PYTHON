# le nombre de mystére

nombre_secret=37
proposition=None
tentatives=0
while nombre_secret != proposition:
   proposition=int(input("Ton nombre :"))
   tentatives +=1
   if proposition > nombre_secret:
        print("Trop grand")
   elif proposition < nombre_secret:
        print("Trop petit")
else:
        mot_essai="essai"if tentatives==1 else"essais"
        print(f"Bravo, trouvé en {tentatives} {mot_essai}")



