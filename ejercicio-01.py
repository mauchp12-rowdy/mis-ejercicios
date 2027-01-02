# Ejercicio 01 - Mi ciclo de inversion en GBM
# Autor: Mau
# Cambia el aporte y vuelve a correrlo para ver que pasa.

aporte_semanal = 300
empresas = ["Cemex", "Walmart de Mexico", "Fibra Uno", "FEMSA"]

print("Mi plan de inversion")
print("-------------------")

for semana, empresa in enumerate(empresas, start=1):
    print(f"Semana {semana}: ${aporte_semanal} en {empresa}")

total = aporte_semanal * len(empresas)
print("-------------------")
print(f"Total del ciclo de {len(empresas)} semanas: ${total}")
