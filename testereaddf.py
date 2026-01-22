import pandas as pd




df = pd.read_excel("santander2.xls", nrows=5, header=None)
df2 = pd.read_excel("teste2.xls", nrows=5, header=None)

print(df)
print(df2)

primeira_celula = str(df.iat[0, 0]).lower()

if 'extrato' in primeira_celula:
    print(primeira_celula)



