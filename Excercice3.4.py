article = input("Nom de l'article : ")
prix = float(input("Prix de l'article : "))
quantite = int(input("Quantité : "))

total = prix * quantite
tva = total * 20 / 100
total_ttc = total + tva

print("\n------ TICKET DE CAISSE ------")
print(f"Article : {article}")
print(f"Prix :    {prix:.2f} FCFA")
print(f"Quantité : {quantite}")
print("------------------------------")
print(f"Total HT :  {total:.2f} FCFA")
print(f"TVA (20%) : {tva:.2f} FCFA")
print(f"Total TTC : {total_ttc:.2f} FCFA")
print("------------------------------")