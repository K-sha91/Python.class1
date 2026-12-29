# Tu tiens la caisse d’un hanout. Un client achète plusieurs fois le même article, et tu lui fais une remise.

# Le programme demande : l’article, son prix, la quantité, puis la remise en %. Il affiche : le total, la remise en dirhams et le prix à payer.

# Exemple :

# Article : Cahier
# Prix : 12.5
# Quantité : 3
# Remise en % : 10
# 3 x Cahier
# Total   : 37.50 DH
# Remise  : 3.75 DH
# À payer : 33.75 DH
# Pour t’aider : fais un calcul par ligne, chacun dans sa variable. Remise = total × 10 / 100.

# Critères de réussite
# Chaque montant a deux chiffres après la virgule.
# Un stylo à 4 DH, sans remise (0), donne 4.00 DH à payer.
Article = input("nom de l'article :")
Prix = float(input("Ecris Le Prix :"))
Quantité = int(input("la Quantité :"))
Remise_en = float(input("remis en % :"))

total = Prix * Quantité
Remis = total * Remise_en / 100
A_payer = total - Remis
print(f"A payer : {A_payer:.2f} DH")