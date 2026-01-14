import pandas as pd

df = pd.read_excel("./aula_02/vendas_eletronicos.xlsx")
print(df.head(10))

print('\nMaior Valor:')
print(df["Faturamento Total (R$)"].max())

print('\nMenor Valor:')
print(df["Faturamento Total (R$)"].min())

print('\nTotal da Série:')
print(df["Faturamento Total (R$)"].sum())

print('\nMédia dos Valores:')
print(df["Faturamento Total (R$)"].mean())

print("\nFiltrando os valores acima da média: ")
media = df["Faturamento Total (R$)"].mean()
print(df[df["Faturamento Total (R$)"] > media])
