"""
Lista de Exercícios – Estrutura de Decisão
"""

import math


# ─────────────────────────────────────────
# Exercício 01 – Maior de dois números
# ─────────────────────────────────────────
def ex01():
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))
    if a > b:
        print(f"O maior é: {a}")
    elif b > a:
        print(f"O maior é: {b}")
    else:
        print("Os números são iguais.")


# ─────────────────────────────────────────
# Exercício 02 – Positivo ou negativo
# ─────────────────────────────────────────
def ex02():
    valor = float(input("Digite um valor: "))
    if valor > 0:
        print("O valor é positivo.")
    elif valor < 0:
        print("O valor é negativo.")
    else:
        print("O valor é zero.")


# ─────────────────────────────────────────
# Exercício 03 – Feminino ou Masculino
# ─────────────────────────────────────────
def ex03():
    letra = input("Digite F ou M: ").strip().upper()
    if letra == "F":
        print("Feminino")
    elif letra == "M":
        print("Masculino")
    else:
        print("Sexo Inválido.")


# ─────────────────────────────────────────
# Exercício 04 – Vogal ou consoante
# ─────────────────────────────────────────
def ex04():
    letra = input("Digite uma letra: ").strip().lower()
    if len(letra) != 1 or not letra.isalpha():
        print("Entrada inválida.")
    elif letra in "aeiou":
        print(f"'{letra.upper()}' é uma VOGAL.")
    else:
        print(f"'{letra.upper()}' é uma CONSOANTE.")


# ─────────────────────────────────────────
# Exercício 05 – Aprovado / Reprovado (2 notas)
# ─────────────────────────────────────────
def ex05():
    n1 = float(input("1ª nota: "))
    n2 = float(input("2ª nota: "))
    media = (n1 + n2) / 2
    print(f"Média: {media:.2f}")
    if media == 10:
        print("Aprovado com Distinção")
    elif media >= 7:
        print("Aprovado")
    else:
        print("Reprovado")


# ─────────────────────────────────────────
# Exercício 06 – Maior de três números
# ─────────────────────────────────────────
def ex06():
    a = float(input("1º número: "))
    b = float(input("2º número: "))
    c = float(input("3º número: "))
    print(f"O maior é: {max(a, b, c)}")


# ─────────────────────────────────────────
# Exercício 07 – Maior e menor de três números
# ─────────────────────────────────────────
def ex07():
    a = float(input("1º número: "))
    b = float(input("2º número: "))
    c = float(input("3º número: "))
    print(f"Maior: {max(a, b, c)}")
    print(f"Menor: {min(a, b, c)}")


# ─────────────────────────────────────────
# Exercício 08 – Produto mais barato
# ─────────────────────────────────────────
def ex08():
    p1 = float(input("Preço do produto 1: R$ "))
    p2 = float(input("Preço do produto 2: R$ "))
    p3 = float(input("Preço do produto 3: R$ "))
    menor = min(p1, p2, p3)
    if menor == p1:
        print("Compre o produto 1!")
    elif menor == p2:
        print("Compre o produto 2!")
    else:
        print("Compre o produto 3!")
    print(f"Preço: R$ {menor:.2f}")


# ─────────────────────────────────────────
# Exercício 09 – Três números em ordem decrescente
# ─────────────────────────────────────────
def ex09():
    nums = [float(input(f"{i+1}º número: ")) for i in range(3)]
    nums.sort(reverse=True)
    print(f"Ordem decrescente: {nums[0]}, {nums[1]}, {nums[2]}")


# ─────────────────────────────────────────
# Exercício 10 – Saudação pelo turno
# ─────────────────────────────────────────
def ex10():
    turno = input("Turno (M-Matutino / V-Vespertino / N-Noturno): ").strip().upper()
    if turno == "M":
        print("Bom Dia!")
    elif turno == "V":
        print("Boa Tarde!")
    elif turno == "N":
        print("Boa Noite!")
    else:
        print("Valor Inválido!")


# ─────────────────────────────────────────
# Exercício 11 – Reajuste salarial Tabajara
# ─────────────────────────────────────────
def ex11():
    salario = float(input("Salário atual: R$ "))
    if salario <= 280:
        percentual = 20
    elif salario <= 700:
        percentual = 15
    elif salario <= 1500:
        percentual = 10
    else:
        percentual = 5

    aumento = salario * (percentual / 100)
    novo_salario = salario + aumento

    print(f"\nSalário antes do reajuste: R$ {salario:.2f}")
    print(f"Percentual de aumento:      {percentual}%")
    print(f"Valor do aumento:           R$ {aumento:.2f}")
    print(f"Novo salário:               R$ {novo_salario:.2f}")


# ─────────────────────────────────────────
# Exercício 12 – Folha de pagamento com IR
# ─────────────────────────────────────────
def ex12():
    valor_hora = float(input("Valor da hora: R$ "))
    horas = float(input("Horas trabalhadas no mês: "))
    bruto = valor_hora * horas

    if bruto <= 900:
        taxa_ir = 0
        desc_ir = "isento"
    elif bruto <= 1500:
        taxa_ir = 0.05
        desc_ir = "5%"
    elif bruto <= 2500:
        taxa_ir = 0.10
        desc_ir = "10%"
    else:
        taxa_ir = 0.20
        desc_ir = "20%"

    taxa_inss = 0.10   # INSS fixo conforme exemplo do enunciado
    taxa_fgts = 0.11

    ir = bruto * taxa_ir
    inss = bruto * taxa_inss
    fgts = bruto * taxa_fgts
    total_descontos = ir + inss
    liquido = bruto - total_descontos

    print(f"\nSalário Bruto ({valor_hora} * {horas:.0f}): R$ {bruto:.2f}")
    print(f"(-) IR ({desc_ir}):              R$ {ir:.2f}")
    print(f"(-) INSS (10%):                  R$ {inss:.2f}")
    print(f"FGTS (11%):                      R$ {fgts:.2f}")
    print(f"Total de descontos:              R$ {total_descontos:.2f}")
    print(f"Salário Líquido:                 R$ {liquido:.2f}")


# ─────────────────────────────────────────
# Exercício 13 – Dia da semana
# ─────────────────────────────────────────
def ex13():
    dias = {1: "Domingo", 2: "Segunda-feira", 3: "Terça-feira",
            4: "Quarta-feira", 5: "Quinta-feira", 6: "Sexta-feira", 7: "Sábado"}
    num = int(input("Digite um número (1 a 7): "))
    print(dias.get(num, "Valor inválido!"))


# ─────────────────────────────────────────
# Exercício 14 – Conceito por média
# ─────────────────────────────────────────
def ex14():
    n1 = float(input("1ª nota: "))
    n2 = float(input("2ª nota: "))
    media = (n1 + n2) / 2

    if media >= 9.0:
        conceito = "A"
    elif media >= 7.5:
        conceito = "B"
    elif media >= 6.0:
        conceito = "C"
    elif media >= 4.0:
        conceito = "D"
    else:
        conceito = "E"

    situacao = "APROVADO" if conceito in ("A", "B", "C") else "REPROVADO"
    print(f"\nNota 1: {n1:.1f} | Nota 2: {n2:.1f}")
    print(f"Média: {media:.2f} | Conceito: {conceito} | Situação: {situacao}")


# ─────────────────────────────────────────
# Exercício 15 – Triângulo
# ─────────────────────────────────────────
def ex15():
    a = float(input("Lado A: "))
    b = float(input("Lado B: "))
    c = float(input("Lado C: "))

    if a + b > c and a + c > b and b + c > a:
        print("Os lados formam um triângulo!")
        if a == b == c:
            print("Tipo: Equilátero")
        elif a == b or b == c or a == c:
            print("Tipo: Isósceles")
        else:
            print("Tipo: Escaleno")
    else:
        print("Os lados NÃO formam um triângulo.")


# ─────────────────────────────────────────
# Exercício 16 – Equação do 2º grau
# ─────────────────────────────────────────
def ex16():
    a = float(input("Valor de A: "))
    if a == 0:
        print("A equação não é do segundo grau (A não pode ser zero).")
        return
    b = float(input("Valor de B: "))
    c = float(input("Valor de C: "))

    delta = b ** 2 - 4 * a * c
    print(f"Delta = {delta:.2f}")

    if delta < 0:
        print("A equação não possui raízes reais.")
    elif delta == 0:
        x = -b / (2 * a)
        print(f"A equação possui uma raiz real: x = {x:.4f}")
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"A equação possui duas raízes reais:")
        print(f"  x1 = {x1:.4f}")
        print(f"  x2 = {x2:.4f}")


# ─────────────────────────────────────────
# Exercício 17 – Ano bissexto
# ─────────────────────────────────────────
def ex17():
    ano = int(input("Digite um ano: "))
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        print(f"{ano} é um ano BISSEXTO.")
    else:
        print(f"{ano} NÃO é um ano bissexto.")


# ─────────────────────────────────────────
# Exercício 18 – Validar data
# ─────────────────────────────────────────
def ex18():
    data = input("Digite uma data (dd/mm/aaaa): ").strip()
    try:
        partes = data.split("/")
        if len(partes) != 3:
            raise ValueError
        dia, mes, ano = int(partes[0]), int(partes[1]), int(partes[2])
        if mes < 1 or mes > 12:
            raise ValueError
        dias_por_mes = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        # Verifica bissexto para fevereiro
        if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
            dias_por_mes[2] = 29
        if dia < 1 or dia > dias_por_mes[mes]:
            raise ValueError
        print(f"{data} é uma data VÁLIDA.")
    except ValueError:
        print(f"{data} é uma data INVÁLIDA.")


# ─────────────────────────────────────────
# Exercício 19 – Centenas, dezenas e unidades
# ─────────────────────────────────────────
def ex19():
    num = int(input("Digite um número menor que 1000: "))
    if num < 0 or num >= 1000:
        print("Número fora do intervalo.")
        return

    centenas = num // 100
    dezenas = (num % 100) // 10
    unidades = num % 10

    partes = []
    if centenas > 0:
        partes.append(f"{centenas} {'centena' if centenas == 1 else 'centenas'}")
    if dezenas > 0:
        partes.append(f"{dezenas} {'dezena' if dezenas == 1 else 'dezenas'}")
    if unidades > 0:
        partes.append(f"{unidades} {'unidade' if unidades == 1 else 'unidades'}")

    if not partes:
        print("0 unidades")
    elif len(partes) == 1:
        print(partes[0])
    elif len(partes) == 2:
        print(f"{partes[0]} e {partes[1]}")
    else:
        print(f"{partes[0]}, {partes[1]} e {partes[2]}")


# ─────────────────────────────────────────
# Exercício 20 – Aprovado / Reprovado (3 notas)
# ─────────────────────────────────────────
def ex20():
    n1 = float(input("1ª nota: "))
    n2 = float(input("2ª nota: "))
    n3 = float(input("3ª nota: "))
    media = (n1 + n2 + n3) / 3
    print(f"Média: {media:.2f}")
    if media == 10:
        print("Aprovado com Distinção")
    elif media >= 7:
        print(f"Aprovado – Média: {media:.2f}")
    else:
        print(f"Reprovado – Média: {media:.2f}")


# ─────────────────────────────────────────
# Exercício 21 – Caixa eletrônico
# ─────────────────────────────────────────
def ex21():
    valor = int(input("Valor do saque (R$ 10 a R$ 600): R$ "))
    if valor < 10 or valor > 600 or valor % 10 != 0:
        print("Valor inválido. Deve ser múltiplo de 10, entre R$ 10 e R$ 600.")
        return

    notas = [100, 50, 10, 5, 1]
    restante = valor
    print(f"\nPara sacar R$ {valor}:")
    for nota in notas:
        qtd = restante // nota
        if qtd > 0:
            print(f"  {qtd} nota(s) de R$ {nota}")
        restante -= qtd * nota


# ─────────────────────────────────────────
# Exercício 22 – Par ou ímpar
# ─────────────────────────────────────────
def ex22():
    num = int(input("Digite um número inteiro: "))
    print("Par" if num % 2 == 0 else "Ímpar")


# ─────────────────────────────────────────
# Exercício 23 – Inteiro ou decimal
# ─────────────────────────────────────────
def ex23():
    num = float(input("Digite um número: "))
    if num == round(num):
        print(f"{num} é um número INTEIRO.")
    else:
        print(f"{num} é um número DECIMAL.")


# ─────────────────────────────────────────
# Exercício 24 – Operação com análise do resultado
# ─────────────────────────────────────────
def ex24():
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))
    print("Operações disponíveis: +  -  *  /")
    op = input("Escolha a operação: ").strip()

    if op == "+":
        resultado = a + b
    elif op == "-":
        resultado = a - b
    elif op == "*":
        resultado = a * b
    elif op == "/":
        if b == 0:
            print("Divisão por zero não é permitida.")
            return
        resultado = a / b
    else:
        print("Operação inválida.")
        return

    print(f"Resultado: {resultado}")
    print("Par" if resultado % 2 == 0 else "Ímpar")
    print("Positivo" if resultado > 0 else ("Negativo" if resultado < 0 else "Zero"))
    print("Inteiro" if resultado == int(resultado) else "Decimal")


# ─────────────────────────────────────────
# Exercício 25 – Detetive / crime
# ─────────────────────────────────────────
def ex25():
    perguntas = [
        "Telefonou para a vítima?",
        "Esteve no local do crime?",
        "Mora perto da vítima?",
        "Devia para a vítima?",
        "Já trabalhou com a vítima?",
    ]
    positivas = 0
    for p in perguntas:
        resp = input(f"{p} (s/n): ").strip().lower()
        if resp == "s":
            positivas += 1

    if positivas == 5:
        print("Classificação: ASSASSINO")
    elif positivas >= 3:
        print("Classificação: CÚMPLICE")
    elif positivas == 2:
        print("Classificação: SUSPEITA")
    else:
        print("Classificação: INOCENTE")


# ─────────────────────────────────────────
# Exercício 26 – Posto de combustível
# ─────────────────────────────────────────
def ex26():
    litros = float(input("Quantidade de litros: "))
    tipo = input("Tipo de combustível (A-Álcool / G-Gasolina): ").strip().upper()

    if tipo == "A":
        preco_litro = 1.90
        desconto = 0.03 if litros <= 20 else 0.05
    elif tipo == "G":
        preco_litro = 2.50
        desconto = 0.04 if litros <= 20 else 0.06
    else:
        print("Combustível inválido.")
        return

    total_sem = litros * preco_litro
    valor_desconto = total_sem * desconto
    total = total_sem - valor_desconto

    print(f"\nPreço por litro:  R$ {preco_litro:.2f}")
    print(f"Desconto:         {desconto*100:.0f}%  (R$ {valor_desconto:.2f})")
    print(f"Total a pagar:    R$ {total:.2f}")


# ─────────────────────────────────────────
# Exercício 27 – Fruteira
# ─────────────────────────────────────────
def ex27():
    kg_morango = float(input("Kg de morangos: "))
    kg_maca = float(input("Kg de maçãs: "))

    preco_morango = 2.50 if kg_morango <= 5 else 2.20
    preco_maca = 1.80 if kg_maca <= 5 else 1.50

    total_morango = kg_morango * preco_morango
    total_maca = kg_maca * preco_maca
    total = total_morango + total_maca

    total_kg = kg_morango + kg_maca
    desconto = 0.10 if total_kg > 8 or total > 25 else 0

    valor_desconto = total * desconto
    total_final = total - valor_desconto

    print(f"\nMorango: {kg_morango} kg × R$ {preco_morango:.2f} = R$ {total_morango:.2f}")
    print(f"Maçã:    {kg_maca} kg × R$ {preco_maca:.2f} = R$ {total_maca:.2f}")
    if desconto:
        print(f"Desconto de 10%: -R$ {valor_desconto:.2f}")
    print(f"Total a pagar: R$ {total_final:.2f}")


# ─────────────────────────────────────────
# Exercício 28 – Hipermercado Tabajara (carnes)
# ─────────────────────────────────────────
def ex28():
    print("Tipos de carne disponíveis:")
    print("  1 - Filé Duplo")
    print("  2 - Alcatra")
    print("  3 - Picanha")
    tipo = input("Escolha o tipo (1/2/3): ").strip()

    precos = {
        "1": ("Filé Duplo",  4.90, 5.80),
        "2": ("Alcatra",     5.90, 6.80),
        "3": ("Picanha",     6.90, 7.80),
    }

    if tipo not in precos:
        print("Tipo inválido.")
        return

    nome, preco_ate5, preco_acima5 = precos[tipo]
    qtd = float(input(f"Quantidade de {nome} (kg): "))
    preco_kg = preco_ate5 if qtd <= 5 else preco_acima5
    total = qtd * preco_kg

    cartao = input("Pagamento com cartão Tabajara? (s/n): ").strip().lower()
    desconto = total * 0.05 if cartao == "s" else 0
    total_final = total - desconto

    print("\n" + "=" * 35)
    print("         CUPOM FISCAL")
    print("=" * 35)
    print(f"Produto:          {nome}")
    print(f"Quantidade:       {qtd:.2f} kg")
    print(f"Preço por kg:     R$ {preco_kg:.2f}")
    print(f"Preço total:      R$ {total:.2f}")
    print(f"Pagamento:        {'Cartão Tabajara' if cartao == 's' else 'Outro'}")
    if desconto:
        print(f"Desconto (5%):   -R$ {desconto:.2f}")
    print(f"Valor a pagar:    R$ {total_final:.2f}")
    print("=" * 35)


# ─────────────────────────────────────────
# Menu principal
# ─────────────────────────────────────────
if __name__ == "__main__":
    exercicios = {
        "1":  ("Maior de dois números", ex01),
        "2":  ("Positivo ou negativo", ex02),
        "3":  ("Feminino ou Masculino", ex03),
        "4":  ("Vogal ou consoante", ex04),
        "5":  ("Aprovado / Reprovado (2 notas)", ex05),
        "6":  ("Maior de três números", ex06),
        "7":  ("Maior e menor de três números", ex07),
        "8":  ("Produto mais barato", ex08),
        "9":  ("Três números em ordem decrescente", ex09),
        "10": ("Saudação pelo turno", ex10),
        "11": ("Reajuste salarial Tabajara", ex11),
        "12": ("Folha de pagamento com IR", ex12),
        "13": ("Dia da semana", ex13),
        "14": ("Conceito por média", ex14),
        "15": ("Triângulo", ex15),
        "16": ("Equação do 2º grau", ex16),
        "17": ("Ano bissexto", ex17),
        "18": ("Validar data", ex18),
        "19": ("Centenas, dezenas e unidades", ex19),
        "20": ("Aprovado / Reprovado (3 notas)", ex20),
        "21": ("Caixa eletrônico", ex21),
        "22": ("Par ou ímpar", ex22),
        "23": ("Inteiro ou decimal", ex23),
        "24": ("Operação com análise do resultado", ex24),
        "25": ("Detetive / crime", ex25),
        "26": ("Posto de combustível", ex26),
        "27": ("Fruteira", ex27),
        "28": ("Hipermercado Tabajara – carnes", ex28),
    }

    print("=" * 50)
    print("  Lista 2 – Estrutura de Decisão")
    print("=" * 50)
    for num, (desc, _) in exercicios.items():
        print(f"  {num:>2}. {desc}")
    print("   0. Sair")
    print("=" * 50)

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
