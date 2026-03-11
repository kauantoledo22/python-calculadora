nome = input("digite o nome do estudante:")

soma_notas = 0
quantidade_trimeste = 3
meta_aprovaçao = 180

for i in range(1, quantidade_trimeste + 1):
    nota = float (input("informe a nota {i}º"))
soma_notas +=nota

print ("-"* 30)
print(f"Estudante:{nome}")
print(f"pontuação Total: {soma_notas}")

if soma_notas >= meta_aprovaçakauao:
    print("Status: APROVADÃO! Parabens!! Finalmente")
else:
    ponto_faltantes = meta_aprovaçao - soma_notas
    print("Status: TENTE OUTRA VEZ!!")
    print(f"Faltaram {ponto_faltantes} ponto para atingir o minimo de{meta_aprovaçao}.")

