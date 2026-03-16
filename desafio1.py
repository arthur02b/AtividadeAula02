# -*- coding: utf-8 -*-
"""
Created on Mon Mar 16 11:48:59 2026

@author: arthu
"""

estoque = [
    {"nome": "Notebook", "preco": 3500, "quantidade": 5},
    {"nome": "Mouse", "preco": 80, "quantidade": 20},
    {"nome": "Teclado", "preco": 150, "quantidade": 10},
    {"nome": "Monitor", "preco": 900, "quantidade": 3},
    {"nome": "Headset", "preco": 250, "quantidade": 0}
]

valor_total = 0

print("Produtos com valor total acima de R$ 500:\n")

for item in estoque:
    valor_item = item["preco"] * item["quantidade"]
    valor_total += valor_item

    if valor_item > 500:
        print(item["nome"], "- Valor em estoque: R$", valor_item)

print("\nValor total do estoque: R$", valor_total)

produtos_em_falta = [item["nome"] for item in estoque if item["quantidade"] == 0]

print("\nProdutos em falta:", produtos_em_falta)

