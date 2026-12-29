Prix_au_compteur = float(input("entre the number in the counter :"))
Heure = int(input("how time is it :"))
if Heure > 23 or Heure < 6 :
    print("Heure introuvable") 
elif Heure >= 20 or Heure <= 6:
    À_paye = Prix_au_compteur * 1.5
    print(À_paye)