media = df["Faturamento Total (R$)"].mean()
print(df[df["Faturamento Total (R$)"] > media])