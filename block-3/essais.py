# répéter avec for
for n in range(1,4):
    print("tour",n)
# calcul un total
total=0
for n in range(1,4):
    total=total+n
    print("tour",n,"total",total)
#répéter avec while
n=1
while n<= 3:
    n=n+1
print("n à la sortie: ",n)
#sauter un tour ou sortir
for n in range(1,8):
    if n == 3:
     continue
    if n== 6:
       break
    print(n)

## exercices guidés:
#Question1: valeur de n:1,2,3. et valeur de total: 1,3,6
# question2: l'exécution de condition repeter sans arrête
# question3:
for n in range(1,10,4):
   if n==4:
       continue
   if n==8:
      break
   print(n)
   # le code arrête a 8 because break
   #question4:
while True:
    mot=input("enter  un Mot: ")
    if mot=="stop":
       print("le mot est correct")
    break
    print("le mot est uncorrect")

