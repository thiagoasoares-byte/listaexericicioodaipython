"""
Lista de Exercícios – Strings (Python)
"""

import random


# ─────────────────────────────────────────
# Exercício 1 – Tamanho de strings
# ─────────────────────────────────────────
def ex01():
    s1 = input("Digite a 1ª string: ")
    s2 = input("Digite a 2ª string: ")
    print(f"\nString 1: '{s1}' | Tamanho: {len(s1)}")
    print(f"String 2: '{s2}' | Tamanho: {len(s2)}")
    print("Mesmo tamanho." if len(s1) == len(s2) else "Tamanhos diferentes.")
    print("Conteúdo igual." if s1 == s2 else "Conteúdo diferente.")


# ─────────────────────────────────────────
# Exercício 2 – Nome ao contrário em maiúsculas
# ─────────────────────────────────────────
def ex02():
    nome = input("Digite seu nome: ")
    print(nome[::-1].upper())


# ─────────────────────────────────────────
# Exercício 3 – Nome na vertical
# ─────────────────────────────────────────
def ex03():
    nome = input("Digite seu nome: ")
    for letra in nome:
        print(letra)


# ─────────────────────────────────────────
# Exercício 4 – Nome em escada crescente
# ─────────────────────────────────────────
def ex04():
    nome = input("Digite seu nome: ")
    for i in range(1, len(nome) + 1):
        print(nome[:i])


# ─────────────────────────────────────────
# Exercício 5 – Escada decrescente (invertida)
# ─────────────────────────────────────────
def ex05():
    nome = input("Digite seu nome: ")
    for i in range(len(nome), 0, -1):
        print(nome[:i])


# ─────────────────────────────────────────
# Exercício 6 – Data por extenso
# ─────────────────────────────────────────
def ex06():
    meses = [
        "", "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
        "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
    ]
    data = input("Digite uma data (dd/mm/aaaa): ").strip()
    try:
        partes = data.split("/")
        dia, mes, ano = int(partes[0]), int(partes[1]), partes[2]
        print(f"{dia} de {meses[mes]} de {ano}")
    except (ValueError, IndexError):
        print("Formato de data inválido.")


# ─────────────────────────────────────────
# Exercício 7 – Contar espaços e vogais
# ─────────────────────────────────────────
def ex07():
    frase = input("Digite uma frase: ")
    espacos = frase.count(" ")
    vogais = "aeiouAEIOU"
    contagem = {v: frase.count(v) for v in vogais if frase.count(v) > 0}
    total_vogais = sum(contagem.values())

    print(f"Espaços:      {espacos}")
    print(f"Total de vogais: {total_vogais}")
    for v, qtd in sorted(contagem.items(), key=lambda x: x[0].lower()):
        print(f"  '{v}': {qtd}x")


# ─────────────────────────────────────────
# Exercício 8 – Palíndromo
# ─────────────────────────────────────────
def ex08():
    texto = input("Digite uma sequência de caracteres: ")
    limpo = texto.replace(" ", "").lower()
    if limpo == limpo[::-1]:
        print(f"'{texto}' É um palíndromo!")
    else:
        print(f"'{texto}' NÃO é um palíndromo.")


# ─────────────────────────────────────────
# Exercício 9 – Verificação de CPF
# ─────────────────────────────────────────
def ex09():
    cpf_input = input("Digite o CPF (xxx.xxx.xxx-xx): ").strip()
    # Remove formatação
    cpf = cpf_input.replace(".", "").replace("-", "")

    if len(cpf) != 11 or not cpf.isdigit():
        print("CPF inválido (formato incorreto).")
        return

    # Verifica sequências repetidas (ex: 111.111.111-11)
    if len(set(cpf)) == 1:
        print("CPF inválido.")
        return

    def calcular_digito(parcial):
        n = len(parcial) + 1
        soma = sum(int(d) * (n - i) for i, d in enumerate(parcial))
        resto = soma % 11
        return 0 if resto < 2 else 11 - resto

    d1 = calcular_digito(cpf[:9])
    d2 = calcular_digito(cpf[:10])

    if d1 == int(cpf[9]) and d2 == int(cpf[10]):
        print(f"CPF {cpf_input} é VÁLIDO.")
    else:
        print(f"CPF {cpf_input} é INVÁLIDO.")


# ─────────────────────────────────────────
# Exercício 10 – Número por extenso (até 99)
# ─────────────────────────────────────────
def ex10():
    unidades = [
        "zero", "um", "dois", "três", "quatro", "cinco",
        "seis", "sete", "oito", "nove", "dez", "onze", "doze",
        "treze", "quatorze", "quinze", "dezesseis", "dezessete",
        "dezoito", "dezenove"
    ]
    dezenas = [
        "", "", "vinte", "trinta", "quarenta", "cinquenta",
        "sessenta", "setenta", "oitenta", "noventa"
    ]

    num = int(input("Digite um número (0 a 99): "))
    if num < 0 or num > 99:
        print("Número fora do intervalo.")
        return

    if num < 20:
        print(unidades[num])
    elif num % 10 == 0:
        print(dezenas[num // 10])
    else:
        print(f"{dezenas[num // 10]} e {unidades[num % 10]}")


# ─────────────────────────────────────────
# Exercício 11 – Jogo da Forca
# ─────────────────────────────────────────
def ex11():
    palavras = ["python", "programacao", "computador", "algoritmo",
                "funcao", "variavel", "condicional", "iteracao"]
    palavra = random.choice(palavras)
    letras_certas = set()
    letras_erradas = set()
    tentativas = 6

    print("\n=== JOGO DA FORCA ===")
    while tentativas > 0:
        oculta = " ".join(l if l in letras_certas else "_" for l in palavra)
        print(f"\nPalavra: {oculta}")
        print(f"Erros ({tentativas} tentativas restantes): {' '.join(sorted(letras_erradas))}")

        if all(l in letras_certas for l in palavra):
            print(f"\nParabéns! Você acertou: '{palavra}'")
            return

        letra = input("Digite uma letra: ").strip().lower()
        if len(letra) != 1 or not letra.isalpha():
            print("Entrada inválida.")
            continue
        if letra in letras_certas or letra in letras_erradas:
            print("Você já tentou essa letra.")
            continue

        if letra in palavra:
            letras_certas.add(letra)
            print("Acertou!")
        else:
            letras_erradas.add(letra)
            tentativas -= 1
            print("Errou!")

    print(f"\nGame over! A palavra era: '{palavra}'")


# ─────────────────────────────────────────
# Exercício 12 – Corrigir telefone
# ─────────────────────────────────────────
def ex12():
    tel = input("Digite o telefone (apenas dígitos, 7 ou 8): ").strip()
    tel = "".join(c for c in tel if c.isdigit())

    if len(tel) == 7:
        tel_corrigido = "3" + tel
        print(f"Telefone ajustado: {tel_corrigido[:4]}-{tel_corrigido[4:]}")
    elif len(tel) == 8:
        print(f"Telefone: {tel[:4]}-{tel[4:]}")
    else:
        print("Número de dígitos inválido.")


# ─────────────────────────────────────────
# Exercício 13 – Palavra embaralhada
# ─────────────────────────────────────────
def ex13():
    palavras = ["python", "forca", "escada", "palíndromo", "algoritmo"]
    palavra = random.choice(palavras)
    embaralhada = list(palavra)
    random.shuffle(embaralhada)
    embaralhada_str = "".join(embaralhada)

    print(f"\nPalavra embaralhada: {embaralhada_str}")
    tentativas = 3
    while tentativas > 0:
        chute = input("Adivinhe a palavra: ").strip().lower()
        if chute == palavra:
            print("Correto! Você acertou!")
            return
        tentativas -= 1
        print(f"Errado! Ainda {'uma tentativa' if tentativas == 1 else f'{tentativas} tentativas'}.")

    print(f"Game over! A palavra era: '{palavra}'")


# ─────────────────────────────────────────
# Exercício 14 – Leet Speak
# ─────────────────────────────────────────
def ex14():
    tabela_leet = {
        'a': '4', 'e': '3', 'i': '1', 'o': '0', 't': '7',
        's': '5', 'l': '1', 'b': '8', 'g': '9',
        'A': '4', 'E': '3', 'I': '1', 'O': '0', 'T': '7',
        'S': '5', 'L': '1', 'B': '8', 'G': '9',
    }
    texto = input("Digite um texto para converter em Leet Speak: ")
    resultado = "".join(tabela_leet.get(c, c) for c in texto)
    print(f"Leet Speak: {resultado}")


# ─────────────────────────────────────────
# Menu principal
# ─────────────────────────────────────────
if __name__ == "__main__":
    exercicios = {
        "1":  ("Tamanho de strings", ex01),
        "2":  ("Nome ao contrário em maiúsculas", ex02),
        "3":  ("Nome na vertical", ex03),
        "4":  ("Nome em escada crescente", ex04),
        "5":  ("Escada decrescente (invertida)", ex05),
        "6":  ("Data por extenso", ex06),
        "7":  ("Contar espaços e vogais", ex07),
        "8":  ("Palíndromo", ex08),
        "9":  ("Verificação de CPF", ex09),
        "10": ("Número por extenso (até 99)", ex10),
        "11": ("Jogo da Forca", ex11),
        "12": ("Corrigir telefone", ex12),
        "13": ("Palavra embaralhada", ex13),
        "14": ("Leet Speak", ex14),
    }

    print("=" * 45)
    print("  Lista 3 – Strings (Python)")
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
