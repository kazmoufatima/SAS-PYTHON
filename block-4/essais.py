# écrire une fonction
def double(x):
    return x*2
print(double(4))
print(double(10)+1)
# print ou return
def double_affiche(x):
    print(x*2)

def double (x):
    return x*2

a= double_affiche(4)
b= double(4)
print("a=",a)
print("b=",b)
print("b=",b,"et b+1=",b+1)
# renvoyer deux valeurs

# Vérifier avec assert 
def double (x):
    return x*2
assert double(0)==0
assert double(4)==8
assert double(-1)==-2
print("tous va bien")

## exercices guidés
# question 1: parce que la fonction print seulement montre la valeur à l'écran
# question 2: le message afichés c'est assertionerror
def mention (note):
    return(note)
print(mention(10)*2)
print(mention(12)/2)

