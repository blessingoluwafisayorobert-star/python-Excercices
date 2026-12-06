budget = 150
train = 45.50
hotel = 62
repas = 14.90

reste = budget - train - hotel

nombre_repas = int(reste // repas)

argent_restant = reste - (nombre_repas * repas)

print("Nombre de repas complets :", nombre_repas)
print("Argent restant :", round(argent_restant, 2), "€")