"""
Lista de Exercícios – Estrutura Sequencial
Fonte: exercicios.dunossauro.com
"""

import math

# ─────────────────────────────────────────
# Exercício 1 – Alô mundo
# ─────────────────────────────────────────
def ex01():
    print("Alô mundo")


# ─────────────────────────────────────────
# Exercício 2 – Mostrar número informado
# ─────────────────────────────────────────
def ex02():
    numero = input("Digite um número: ")
    print(f"O número informado foi {numero}")


# ─────────────────────────────────────────
# Exercício 3 – Soma de dois números
# ─────────────────────────────────────────
def ex03():
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    print(f"A soma é: {a + b}")


# ─────────────────────────────────────────
# Exercício 4 – Média das 4 notas bimestrais
# ─────────────────────────────────────────
def ex04():
    n1 = float(input("1ª nota: "))
    n2 = float(input("2ª nota: "))
    n3 = float(input("3ª nota: "))
    n4 = float(input("4ª nota: "))
    media = (n1 + n2 + n3 + n4) / 4
    print(f"Média: {media:.2f}")


# ─────────────────────────────────────────
# Exercício 5 – Metros para centímetros
# ─────────────────────────────────────────
def ex05():
    metros = float(input("Digite o valor em metros: "))
    print(f"{metros} metro(s) = {metros * 100:.2f} centímetros")


# ─────────────────────────────────────────
# Exercício 6 – Área do círculo
# ─────────────────────────────────────────
def ex06():
    raio = float(input("Digite o raio do círculo: "))
    area = math.pi * raio ** 2
    print(f"Área do círculo: {area:.4f}")


# ─────────────────────────────────────────
# Exercício 7 – Área do quadrado e dobro
# ─────────────────────────────────────────
def ex07():
    lado = float(input("Digite o lado do quadrado: "))
    area = lado ** 2
    print(f"Área: {area:.2f}")
    print(f"Dobro da área: {area * 2:.2f}")


# ─────────────────────────────────────────
# Exercício 8 – Salário mensal
# ─────────────────────────────────────────
def ex08():
    valor_hora = float(input("Quanto você ganha por hora? R$ "))
    horas = float(input("Quantas horas trabalhou no mês? "))
    salario = valor_hora * horas
    print(f"Salário total do mês: R$ {salario:.2f}")


# ─────────────────────────────────────────
# Exercício 9 – Fahrenheit para Celsius
# ─────────────────────────────────────────
def ex09():
    f = float(input("Digite a temperatura em Fahrenheit: "))
    c = 5 * ((f - 32) / 9)
    print(f"{f}°F = {c:.2f}°C")


# ─────────────────────────────────────────
# Exercício 10 – Celsius para Fahrenheit
# ─────────────────────────────────────────
def ex10():
    c = float(input("Digite a temperatura em Celsius: "))
    f = (c * 9 / 5) + 32
    print(f"{c}°C = {f:.2f}°F")


# ─────────────────────────────────────────
# Exercício 11 – Operações com três números
# ─────────────────────────────────────────
def ex11():
    a = int(input("Digite o primeiro número inteiro: "))
    b = int(input("Digite o segundo número inteiro: "))
    c = float(input("Digite o número real: "))

    resultado_a = (2 * a) * (b / 2)
    resultado_b = (3 * a) + c
    resultado_c = c ** 3

    print(f"(a) Produto do dobro do 1º com a metade do 2º: {resultado_a:.2f}")
    print(f"(b) Soma do triplo do 1º com o 3º: {resultado_b:.2f}")
    print(f"(c) Terceiro elevado ao cubo: {resultado_c:.2f}")


# ─────────────────────────────────────────
# Exercício 12 – Gigabytes para Megabytes
# ─────────────────────────────────────────
def ex12():
    gb = float(input("Digite o valor em Gigabytes: "))
    mb = gb * 1024
    print(f"{gb} GB = {mb:.2f} MB")


# ─────────────────────────────────────────
# Exercício 13 – Gigabytes para MB e KB
# ─────────────────────────────────────────
def ex13():
    gb = float(input("Digite o valor em Gigabytes: "))
    mb = gb * 1024
    kb = mb * 1024
    print(f"{gb} GB = {mb:.2f} MB = {kb:.2f} KB")


# ─────────────────────────────────────────
# Exercício 14 – Multa do pescador
# ─────────────────────────────────────────
def ex14():
    peso = float(input("Quantos kg de peixes foram capturados? "))
    limite = 50
    preco_multa = 4.0

    if peso > limite:
        excesso = peso - limite
        multa = excesso * preco_multa
        print(f"Excesso: {excesso:.2f} kg")
        print(f"Multa: R$ {multa:.2f}")
    else:
        print("Sem excesso. Nenhuma multa.")


# ─────────────────────────────────────────
# Exercício 15 – Salário com descontos
# ─────────────────────────────────────────
def ex15():
    bruto = float(input("Digite o salário bruto: R$ "))
    ir = bruto * 0.11
    inss = bruto * 0.08
    sindicato = bruto * 0.05
    liquido = bruto - ir - inss - sindicato

    print(f"\nSalário Bruto:      R$ {bruto:.2f}")
    print(f"(-) IR (11%):       R$ {ir:.2f}")
    print(f"(-) INSS (8%):      R$ {inss:.2f}")
    print(f"(-) Sindicato (5%): R$ {sindicato:.2f}")
    print(f"Salário Líquido:    R$ {liquido:.2f}")


# ─────────────────────────────────────────
# Exercício 16 – Loja de tintas (básico)
# ─────────────────────────────────────────
def ex16():
    area = float(input("Digite a área a ser pintada (m²): "))
    cobertura_litro = 3          # 1 litro cobre 3 m²
    litros_lata = 18
    preco_lata = 80.0

    litros_necessarios = area / cobertura_litro
    latas = math.ceil(litros_necessarios / litros_lata)
    custo = latas * preco_lata

    print(f"Litros necessários: {litros_necessarios:.2f} L")
    print(f"Latas necessárias:  {latas}")
    print(f"Custo total:        R$ {custo:.2f}")


# ─────────────────────────────────────────
# Exercício 17 – Loja de tintas (avançado)
# ─────────────────────────────────────────
def ex17():
    area = float(input("Digite a área a ser pintada (m²): "))
    cobertura_litro = 6          # 1 litro cobre 6 m²
    folga = 1.10                 # 10% de folga

    litros_necessarios = (area / cobertura_litro) * folga

    # Opções de recipiente
    litros_lata = 18
    preco_lata = 80.0
    litros_galao = 3.6
    preco_galao = 25.0

    # Calcula custo usando apenas latas de 18L
    latas = math.ceil(litros_necessarios / litros_lata)
    custo_so_latas = latas * preco_lata

    # Calcula custo combinando latas + galões
    latas_combo = int(litros_necessarios // litros_lata)
    restante = litros_necessarios - latas_combo * litros_lata
    galoes = math.ceil(restante / litros_galao)
    custo_combo = latas_combo * preco_lata + galoes * preco_galao

    print(f"Litros necessários (com 10% de folga): {litros_necessarios:.2f} L")
    print(f"\nOpção 1 – Apenas latas (18 L): {latas} lata(s) → R$ {custo_so_latas:.2f}")
    print(f"Opção 2 – Latas + galões: {latas_combo} lata(s) + {galoes} galão(ões) → R$ {custo_combo:.2f}")

    if custo_combo <= custo_so_latas:
        print("→ Melhor opção: Latas + Galões")
    else:
        print("→ Melhor opção: Apenas Latas")


# ─────────────────────────────────────────
# Exercício 18 – Tempo de download
# ─────────────────────────────────────────
def ex18():
    tamanho_mb = float(input("Tamanho do arquivo (MB): "))
    velocidade_mbps = float(input("Velocidade da internet (Mbps): "))

    # 1 MB = 8 Mb (megabits)
    tamanho_mb_bits = tamanho_mb * 8
    tempo_segundos = tamanho_mb_bits / velocidade_mbps

    minutos = int(tempo_segundos // 60)
    segundos = tempo_segundos % 60

    print(f"Tempo aproximado de download: {minutos} min e {segundos:.1f} s")


# ─────────────────────────────────────────
# Menu principal
# ─────────────────────────────────────────
if __name__ == "__main__":
    exercicios = {
        "1": ("Alô mundo", ex01),
        "2": ("Mostrar número informado", ex02),
        "3": ("Soma de dois números", ex03),
        "4": ("Média das 4 notas bimestrais", ex04),
        "5": ("Metros para centímetros", ex05),
        "6": ("Área do círculo", ex06),
        "7": ("Área do quadrado e dobro", ex07),
        "8": ("Salário mensal", ex08),
        "9": ("Fahrenheit para Celsius", ex09),
        "10": ("Celsius para Fahrenheit", ex10),
        "11": ("Operações com três números", ex11),
        "12": ("GB para MB", ex12),
        "13": ("GB para MB e KB", ex13),
        "14": ("Multa do pescador", ex14),
        "15": ("Salário com descontos", ex15),
        "16": ("Loja de tintas – básico", ex16),
        "17": ("Loja de tintas – avançado", ex17),
        "18": ("Tempo de download", ex18),
    }

    print("=" * 45)
    print("  Lista 1 – Estrutura Sequencial")
    print("=" * 45)
    for num, (desc, _) in exercicios.items():
        print(f"  {num:>2}. {desc}")
    print("   0. Sair")
    print("=" * 45)

    while True:
        escolha = input("\nEscolha um exercício (0 para sair): ").strip()
        if escolha == "0":
            break
        elif escolha in exercicios:
            desc, func = exercicios[escolha]
            print(f"\n─── Exercício {escolha}: {desc} ───")
            func()
        else:
            print("Opção inválida.")
