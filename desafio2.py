# -*- coding: utf-8 -*-
"""
Created on Mon Mar 16 16:19:00 2026

@author: arthu
"""

frase = input("Digite uma frase: ").lower()

palavras = frase.split()

contagem = {}

for palavra in palavras:
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1

total_palavras = len(palavras)

palavras_unicas = len(contagem)

repetidas = [p for p in contagem if contagem[p] > 1]

mais_frequente = max(contagem, key=contagem.get)

print("\n--- RELATÓRIO ---")
print("Total de palavras:", total_palavras)
print("Palavras únicas:", palavras_unicas)
print("Palavras repetidas:", repetidas)
print("Palavra mais frequente:", mais_frequente)
