Note = float(input("Note sur 20 :"))
if Note >= 16:
    print("Très bien")
elif Note >= 14:
    print("Bien")
elif Note >= 12:
    print("Assez bien")
elif Note >= 10:
    print("Passable")
elif Note < 10:
    print("Non admis")     
else: 
    Note < 0 and Note > 20
    print("Note invalide")              