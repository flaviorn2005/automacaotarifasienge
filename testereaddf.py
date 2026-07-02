import pandas as pd




# df = pd.read_excel("santander_novo_layout.xlsx", nrows=5, header=None)
# df2 = pd.read_excel("teste2.xls", nrows=5, header=None)

# print(df)
# print(df2)

# primeira_celula = str(df.iat[0, 0]).lower()
# primeira_celula2 = str(df2.iat[0, 0]).lower()

# print (primeira_celula)
# print (primeira_celula2)


# if 'extrato' in primeira_celula:
#     print(primeira_celula)

filepath = 'santander_novo_layout.xlsx'
# filepath = 'teste2.xls'

dfflag = pd.read_excel(filepath, nrows=5, header=None)
primeira_celula = str(dfflag.iat[0, 0]).lower()
celula_data = str(dfflag.iat[1, 0]).lower()
if 'conta corrente' in primeira_celula:
    # self.flagscaixasantander = 'santander'
    print('santander', primeira_celula)

    df_extrato = pd.read_excel(filepath, skiprows=5)

    df_extrato["Data"] = (
    df_extrato["Data"]
    .str.split(", ").str[1]                      # pega só "2 de abril de 2026"
    .replace({
        "janeiro": "01", "fevereiro": "02", "março": "03", "abril": "04",
        "maio": "05", "junho": "06", "julho": "07", "agosto": "08",
        "setembro": "09", "outubro": "10", "novembro": "11", "dezembro": "12"
    }, regex=True)
    )

    # converter para datetime
    df_extrato["Data"] = pd.to_datetime(df_extrato["Data"], format="%d de %m de %Y")

    # formatar
    df_extrato["Data"] = df_extrato["Data"].dt.strftime("%d/%m/%Y")

    df_extrato = df_extrato.rename(columns={"Descrição": "Histórico"})

    df_extrato['Valor (R$)'] = df_extrato['Crédito (R$)'] + df_extrato['Débito (R$)']

    


    print(df_extrato)

if ('extrato' in primeira_celula) and ('data' in celula_data):
    # self.flagscaixasantander = 'caixa'
    print('caixa', primeira_celula)

    # self.df_extrato = pd.read_excel(filepath, skiprows=1)