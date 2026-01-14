import pandas as pd

data = {
    'Nome': ["Maria", "João", "Isabela"],
    'Idade': [20, 42, 39],
    'Gênero': ["F", "M", "F"],
    'Altura': [1.65, 1.74, 1.80],
}

print(data)

df = pd.DataFrame(data)

print(df)

print('\nVariável Qualitativa Nominal:')
print(df["Nome"])
print('\nVariável Quantitativa Discreta:')
print(df["Idade"])
print('\nVariável Qualitativa Nominal:')
print(df["Gênero"])
print('\nVariável Qualitativa Contínua:')
print(df["Idade"])