# distance entre deux points
import math

x1=float(input("entrer la valeur de X1 : "))
y1=float(input("entrer la valeur de Y1 : "))
x2=float(input("entrer la valeur de X2 : "))
y2=float(input("entrer la valeur de Y2 : "))
distance= float(x2-x1)**2+float(y1-y2)**2
distance= math.hypot(x2 - x1, y2 - y1)
print(f"la distance entre les deux points est : {distance}")

