import pandas as pd

df = pd.read_excel("./aula_02/vendas_roupas.xlsx")
print(df.head(10))

print("\nTotal das quantidades de peças vendidas: ")
print(df["Unidades Vendidas"].sum())

print("\nValor médio dos preços por unidade: ")
print(df["Preço por Unidade (R$)"].mean())

print("\nMaior faturamento total entre os produtos: ")
print(df["Faturamento Total (R$)"].max())

print("\nMenor faturamento total entre os produtos: ")
print(df["Faturamento Total (R$)"].min())

print("\nProdutos com classificação de nível de satisfação baixo.: ")
print(df[df["Satisfação"] == "Baixo"])

