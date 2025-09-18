# Dicionário em Python - Operações Básicas

# 1. Criando e imprimindo um dicionário com 3 pares chave-valor
meu_dicionario = {
    "nome": "victor",
    "idade": 17,
    "cidade": "São Paulo"
}
print("1. Dicionário inicial:", meu_dicionario)

# 2. Adicionando um novo elemento ao dicionário
meu_dicionario["profissao"] = "Engenheiro da computaçao"
print("\n2. Após adicionar 'profissao':", meu_dicionario)

# 3. Modificando um valor existente
meu_dicionario["idade"] = 18
print("\n3. Após modificar 'idade':", meu_dicionario)

# 4. Removendo um item do dicionário
del meu_dicionario["cidade"]
print("\n4. Após remover 'cidade':", meu_dicionario)

# 5. Verificando se uma chave existe no dicionário
chave = "nome"
print(f"\n5. A chave '{chave}' existe no dicionário? {'Sim' if chave in meu_dicionario else 'Não'}")

# 6. Iterando sobre as chaves do dicionário
print("\n6. Chaves do dicionário:")
for chave in meu_dicionario.keys():
    print(f"- {chave}")

# 7. Iterando sobre os valores do dicionário
print("\n7. Valores do dicionário:")
for valor in meu_dicionario.values():
    print(f"- {valor}")

# 8. Iterando sobre os itens (chave-valor) do dicionário
print("\n8. Itens do dicionário (chave-valor):")
for chave, valor in meu_dicionario.items():
    print(f"{chave}: {valor}")