secret = 37
essais = 0
while essais != secret:
    Numberentred = int(input("ton nombre  :"))
    essais = essais + 1
    if Numberentred == secret:
       print(f"Bravo, trouvé en {essais} essaie")
       break
    if Numberentred < secret:
      print("Trop Petit")
    if Numberentred > secret:
      print("Trop Grand ")    


      
      
   