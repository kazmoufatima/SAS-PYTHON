def prix_course(compteur, heure):
    if heure <0 or compteur<0 or heure>23:
       return ("error")
    elif heure>= 20 or heure<6:
      total= compteur*1.5
      return(total)
    else:
      return compteur

assert prix_course(10,19)<=20
assert prix_course(10,20)<=20
assert prix_course(10,5)>=6

print(prix_course)