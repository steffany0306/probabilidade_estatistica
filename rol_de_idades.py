idades = []

while True:
    entrada = input("Digite uma idade (ou 'sair' para encerrar): ")
    
    if entrada.lower() == 'sair':
        break
    
    try:
        idade = int(entrada)
        idades.append(idade)
    except:
        print("Digite um número válido!")

if len(idades) == 0:
    print("Nenhuma idade foi informada.")
else:
    rol = sorted(idades)
    print("\nROL (idades ordenadas):")
    print(rol)

    freq = {}
    for idade in rol:
        freq[idade] = freq.get(idade, 0) + 1

    print("\nFrequência:")
    for idade, f in freq.items():
        print(f"Idade {idade}: {f}")

    print("\nFrequência Acumulada:")
    fac = {}
    acumulado = 0
    for idade in sorted(freq):
        acumulado += freq[idade]
        fac[idade] = acumulado
        print(f"Idade {idade}: {acumulado}")

    print("\nFrequência Relativa:")
    total = len(rol)
    fr = {}
    for idade in freq:
        fr[idade] = freq[idade] / total
        print(f"Idade {idade}: {fr[idade]:.2f}")

    print("\nFrequência Relativa Acumulada:")
    frac = {}
    acumulado_rel = 0
    for idade in sorted(freq):
        acumulado_rel += freq[idade] / total
        frac[idade] = acumulado_rel
        print(f"Idade {idade}: {acumulado_rel:.2f}")