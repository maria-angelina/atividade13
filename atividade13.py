# Peça ao usuário para digitar 3 notas e armazene em uma lista. Depois, calcule a média dessas notas.
notas=[float(input("digite a primeira nota: ")),
float(input("digite a segunda nota: ")),
float(input("digitea terceira nota: "))]

media= sum(notas)/3
print("a media é:",media)