a = float(input("a : "))
b = float(input("b : "))
c = float(input("c : "))
negatifs = 0
if a < 0:
    negatifs += 1
if b < 0:
    negatifs += 1
if c < 0:
    negatifs += 1 
if a == 0 or b == 0 or c == 0:
    print("null")
if negatifs == 0 or negatifs == 2:
    print("positif")
else:
    print("negatif")                   
