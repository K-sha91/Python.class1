Hauteur = int(input("Hauteur : "))

nbr=1
esp=Hauteur-1
for i in range(Hauteur):
    print(" " * esp, "*"*nbr)
    nbr=nbr+2
    esp = esp-1