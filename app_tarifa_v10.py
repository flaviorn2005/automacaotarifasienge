
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


import pandas as pd


import requests
from requests.auth import HTTPBasicAuth

from bs4 import BeautifulSoup


from sqlalchemy import create_engine


from tkinter import filedialog, ttk
import tkinter as tk


from iconeico import *



from datetime import date, datetime


import os
import base64

import logging

import sys

if date.today() > date(2026, 10, 18):
    sys.exit()







class SiengeDriver(object):

    def __init__(self): #, web_driver_path='C:\chromedriver-win64\chromedriver.exe'):
        self.flagscaixasantander = ''
        self.data2 = {
            "entity.cdEmpresa": "5",
            "entity.nuConta": "0000009999",
            # "entity.contaCorrente.flTipoConta": "C", #
            "entity.dtMovimento": "08/01/2026",
            "entity.cdOperacao": "2",
            "contadoroperacao": "0",
            "entity.operacao.flApropriacao": "S",
            # "entity.operacao.tpOperacao": "S", #
            "entity.cdHistoricoPadrao": "1",
            # "entity.histPadrao.deHistoricoPadrao": "Pagamento", #
            "contadorhistPadrao": "0",
            "entity.cdDocumentoByOrigem": "AV",
            # "entity.documentoByOrigem.nmDocumento": "AVISO DE LAN�AMENTO", #
            "entity.documentoByOrigem.flFiscal": "N",
            "entity.nuDocumentoByOrigem": "08012026",
            "contadoroperacaoCtb": "0",
            "entity.operacaoCtb.cdSistemaCtb": "2",
            "paramUsaRegraCtb": "N",
            "entity.vlMovimento": "103,00",
            "contadorcredorDB": "0",
            "contadorempresaDestDB": "0",
            "contadorcontaCorrenteMovimentacaoDest": "0",
            "contadorclienteDB": "0",

            "apropFin[0].status": "I",
            "apropFin[0].apropFinPK.cdCentroCusto": "18",
            "apropFin[0].apropFinPK.cdConta": "23220",
            "apropFin[0].vlApropriado": "103,00",
            "apropFin[0].peApropriado": "100,000000000000",



            "entity.cdOrigemStr": "Caixa e Bancos",
            "entity.status": "I",

        }

        self.data3 = {
            # "entity.cdOrigem": "",
            # "bloqueiaBtAdicionarApropFinanc": "",
            # "entity.contaCorrente.empresa.cdEmpresaView": "14",
            # "entity.contaCorrente.empresa.nmEmpresa": "HABRAS ATIBAIA EMPREENDIMENTOS IMOBILIÁRIOS SPE LTDA",
            "entity.cdEmpresa": "15",
            "entity.nuConta": "0000000103",
            # "entity.contaCorrente.nmConta": "ALESSANDRO SIMARDI",
            # "entity.contaCorrente.cdBanco": "994",
            # "entity.contaCorrente.flTipoConta": "B",
            # "entity.contaCorrente.flTipoContaStr": "Bancária",
            # "entity.contaCorrente.nmAgencia": "ALESSANDRO SIMARDI",
            # "entity.contaCorrente.banco.nmBanco": "CAIXINHA",
            "entity.dtMovimento": "22/01/2026",
            # "entity.dtConciliacaoStr": "",
            "entity.cdOperacao": "4",
            # "entity.operacao.deOperacao": "Transferência",
            "contadoroperacao": "0",
            "entity.operacao.flApropriacao": "N",
            # "entity.operacao.tpOperacao": "C",
            # "entity.operacao.flUso": "B",
            "entity.cdHistoricoPadrao": "16",
            # "entity.histPadrao.deHistoricoPadrao": "Transferência",
            "contadorhistPadrao": "0",
            "entity.cdDocumentoByOrigem": "AV",
            # "entity.documentoByOrigem.nmDocumento": "AVISO DE LANÇAMENTO",
            "entity.documentoByOrigem.flFiscal": "N",
            "entity.nuDocumentoByOrigem": "22012026",
            # "entity.cdOperacaoCtb": "",
            # "entity.operacaoCtb.deOperacaoCtb": "",
            "contadoroperacaoCtb": "0",
            "entity.operacaoCtb.cdSistemaCtb": "2",
            "paramUsaRegraCtb": "N",
            # "entity.deComplHist": "teste",
            "entity.vlMovimento": "100,00",
            # "credor.credorPK.cdCredor": "",
            # "credor.nmCredor": "",
            "contadorcredorDB": "0",
            # "empresaDest.cdEmpresaView": "12",
            # "empresaDest.nmEmpresa": "DELMO SIMÕES FILHO",
            "contadorempresaDestDB": "0",
            "empresaDest.empresaPK.cdEmpresa": "13",
            "contaDest.contaCorrentePK.nuConta": "0000000019",
            # "contaDest.nmConta": "DELMO",
            "contadorcontaCorrenteMovimentacaoDest": "0",
            "contaDest.flTipoConta": "B", #
            # "cliente.clientePK.cdCliente": "",
            # "cliente.nmCliente": "",
            "contadorclienteDB": "0",
            # "entity.usuario.nmUsuario": "FLÁVIO RYOICHI NIKKUNI",
            # "entity.cdUsuario": "FNIKKUNI",
            # "entity.usuarioAlt.nmUsuario": "",
            # "entity.cdUsuarioAlt": "",
            # "entity.dtCadastroComHora": "22/01/2026 - 14:48:21",
            # "entity.dtAlteracaoComHora": "",
            "entity.cdOrigemStr": "Caixa e Bancos",
            "entity.status": "I",
            # "entity.tpOperacao": "",
            # "entity.flContabil": "",
            # "entity.movCxaBcoPK.nuLancamento": "",
            # "flFundoRotulo": "",
            # "formatoSaidaDocumento": "",
            # "cdLogoMarcaReport": ""
        }

        self.bill_data = {
                    "debtorId": 9999,
                    "creditorId": "925",
                    "documentIdentificationId": "REC",
                    "documentNumber": 'TEST_14',
                    "issueDate": '2024-10-31',
                    "installmentsNumber": 1, 
                    "indexId": "0",
                    "baseDate": '2024-10-31',
                    "dueDate":  '2024-10-31',
                    "billDate": '2024-10-31',
                    "totalInvoiceAmount": 1000.00,
                    "discount":"0",
                    "notes": 'Insercao automatizada',
                    "budgetCategories":[
                        {
                            "costCenterId": 99999,
                            "paymentCategoriesId": "2.31.01.05.03".replace('.', ''),
                            "percentage": "100.00"
                        }
                    ]
        }


        self.enginehabras = create_engine(f'postgresql+psycopg2://postgres:H%40br4s###@192.168.0.3:5432/habras_general_database')
        self.enginesienge = create_engine(f'postgresql+psycopg2://postgres:H%40br4s###@192.168.0.3:5432/teste')

        
        self.df_contas = pd.read_sql('select * from checking_accounts', self.enginehabras)

        self.df_empresa = pd.read_sql('select * from ecadempresa', self.enginesienge)

        self.df_cc = pd.read_sql('''select 
            ecadcentrocusto.cdcentrocusto, 
            ecadcentrocusto.cdempresa,
            ecadempreend.cdempreendview,
            ecadempreend.nmempreend,
            ecadempresa.cdempresaview
             from ecadcentrocusto

            left join ecadempreend
            on ecadcentrocusto.cdcentrocusto = ecadempreend.cdempreend

            left join ecadempresa
            on ecadcentrocusto.cdempresa = ecadempresa.cdempresa''', self.enginesienge)

        


        self.api_user = 'habrasconstrutora-testeapi'
        self.api_token = 'EmxLREvxAFmQasH3rHasjg23fPEmB4AA'

        # self.service = Service(ChromeDriverManager().install())
        # self.options = Options()

        # self.web_driver_path = web_driver_path

        # ###
        # self.chrome_install = ChromeDriverManager().install()

        # self.folder = os.path.dirname(self.chrome_install)

        # self.chromedriver_path = os.path.join(self.folder, "chromedriver.exe")

    def __enter__(self):

        # Initialize the web browser for user login
        # self.service = Service(executable_path=self.web_driver_path)
        # self.service = Service(self.chromedriver_path)
        self.service = Service(ChromeDriverManager().install())
        # self.browser = webdriver.Chrome(service = service)
        self.browser = webdriver.Chrome(service=self.service)

        self.browser.get('https://habrasconstrutora.sienge.com.br/sienge/8/index.html#/')
        return self

    def extract_user_auth_token(self)->None:
        # Wait for user to login by waiting for the user photo icon to appear on home screen
        timeout = 240
        element_present = EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/header/div[2]/div[6]/button'))
        WebDriverWait(self.browser, timeout).until(element_present)

        # Get user J-Session Id for Auth
        browser_cookies = self.browser.get_cookies()
        browser_cookies = {cookie['name']: cookie['value'] for cookie in browser_cookies}

        self.cookie = {'JSESSIONID':browser_cookies['JSESSIONID']}


        self.browser.close()

        # print('1')
        # print(self.cookie)
        # return self

    def gen_df(self, filepath):

        dfflag = pd.read_excel(filepath, nrows=5, header=None)
        primeira_celula = str(dfflag.iat[0, 0]).lower()
        celula_data = str(dfflag.iat[1, 0]).lower()
        celula_coldois_linhaum = str(dfflag.iat[0, 1]).lower()

        print("variaveis_celulas", primeira_celula, celula_data, celula_coldois_linhaum)

        if ('data' in primeira_celula) and ('histórico' in celula_coldois_linhaum):
            self.flagscaixasantander = 'santander'
            print(primeira_celula)

            self.df_extrato = pd.read_excel(filepath)

            # self.df_extrato = pd.read_excel(filepath, skiprows=5)

            # self.df_extrato["Data"] = (
            #     self.df_extrato["Data"]
            #     .str.split(", ").str[1]                      # pega só "2 de abril de 2026"
            #     .replace({
            #         "janeiro": "01", "fevereiro": "02", "março": "03", "abril": "04",
            #         "maio": "05", "junho": "06", "julho": "07", "agosto": "08",
            #         "setembro": "09", "outubro": "10", "novembro": "11", "dezembro": "12"
            #     }, regex=True)
            #     )

            # # converter para datetime
            # self.df_extrato["Data"] = pd.to_datetime(self.df_extrato["Data"], format="%d de %m de %Y")

            # # formatar
            # self.df_extrato["Data"] = self.df_extrato["Data"].dt.strftime("%d/%m/%Y")

            # self.df_extrato = self.df_extrato.rename(columns={"Descrição": "Histórico"})

            # self.df_extrato['Valor (R$)'] = self.df_extrato['Crédito (R$)'] + self.df_extrato['Débito (R$)']
            
            self.df_extrato['Valor (R$)'] = self.df_extrato['Valor']
            self.df_extrato['Valor (R$)'] = (
                self.df_extrato['Valor (R$)']
                .str.replace(".", "", regex=False)
                .str.replace(",", ".", regex=False)
                .astype(float)
            )

            
            self.df_extrato = self.df_extrato.dropna(subset=["Data"])

            print(self.df_extrato)
            








        if ('extrato' in primeira_celula) and ('data' in celula_data):
            self.flagscaixasantander = 'caixa'
            print(primeira_celula)

            self.df_extrato = pd.read_excel(filepath, skiprows=1)
        # print(self.df_extrato)
        
        
    
    # def gen_df_empresas(self):
    #     enginesienge = create_engine(f'postgresql+psycopg2://postgres:H%40br4s###@192.168.0.3:5432/teste')
    #     self.dfempresa = pd.read_sql('select * from ecadempresa', enginesienge)
    #     print(self.dfempresa)
        


    # def gen_df_CC(self):
    #     enginesienge = create_engine(f'postgresql+psycopg2://postgres:H%40br4s###@192.168.0.3:5432/teste')
    #     self.dfcc = pd.read_sql('select * from ecadempreend', enginesienge)
    #     print(self.dfcc)



    def upload_titulo(self, bill_data):
        response = requests.post("https://api.sienge.com.br/habrasconstrutora/public/api/v1/bills", json=bill_data, auth=HTTPBasicAuth(self.api_user, self.api_token))
        # print(response)
        # print(response.text)
        return 1 if response.status_code == 201 else 0
        


    def upload_movement(self, data2):
        headers = {
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7,fr-FR;q=0.6,fr;q=0.5,ja-JP;q=0.4,ja;q=0.3,es-ES;q=0.2,es;q=0.1",
            "cache-control": "max-age=0",
            "content-length": "3735",
            "content-type": "application/x-www-form-urlencoded",
            "origin": "https://habrasconstrutora.sienge.com.br",
            "priority": "u=0, i",
            "referer": "https://habrasconstrutora.sienge.com.br/sienge/CXA/addMovimento.do",
            "sec-ch-ua": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\"",
            "sec-fetch-dest": "iframe",
            "sec-fetch-mode": "navigate",
            "sec-fetch-site": "same-origin",
            "sec-fetch-user": "?1",
            "upgrade-insecure-requests": "1",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
        }

        data = {
            "entity.cdOrigem": "",
            "bloqueiaBtAdicionarApropFinanc": "",
            "entity.contaCorrente.empresa.cdEmpresaView": "9999",
            "entity.contaCorrente.empresa.nmEmpresa": "SIMULA��O",
            "entity.cdEmpresa": "5",
            "entity.nuConta": "0000009999",
            "entity.contaCorrente.nmConta": "CAIXA",
            "entity.contaCorrente.cdBanco": "",
            "entity.contaCorrente.flTipoConta": "C",
            "entity.contaCorrente.flTipoContaStr": "CAIXA",
            "entity.contaCorrente.nmAgencia": "",
            "entity.contaCorrente.banco.nmBanco": "",
            "entity.dtMovimento": "07/01/2026",
            "entity.dtConciliacaoStr": "",
            "entity.cdOperacao": "2",
            "entity.operacao.deOperacao": "Pagamento",
            "contadoroperacao": "0",
            "entity.operacao.flApropriacao": "S",
            "entity.operacao.tpOperacao": "S",
            "entity.operacao.flUso": "",
            "entity.cdHistoricoPadrao": "1",
            "entity.histPadrao.deHistoricoPadrao": "Pagamento",
            "contadorhistPadrao": "0",
            "entity.cdDocumentoByOrigem": "AV",
            "entity.documentoByOrigem.nmDocumento": "AVISO DE LAN�AMENTO",
            "entity.documentoByOrigem.flFiscal": "N",
            "entity.nuDocumentoByOrigem": "07012026",
            "entity.cdOperacaoCtb": "",
            "entity.operacaoCtb.deOperacaoCtb": "",
            "contadoroperacaoCtb": "0",
            "entity.operacaoCtb.cdSistemaCtb": "2",
            "paramUsaRegraCtb": "N",
            "entity.deComplHist": "",
            "entity.vlMovimento": "103,00",
            "credor.credorPK.cdCredor": "",
            "credor.nmCredor": "",
            "contadorcredorDB": "0",
            "empresaDest.cdEmpresaView": "",
            "empresaDest.nmEmpresa": "",
            "contadorempresaDestDB": "0",
            "empresaDest.empresaPK.cdEmpresa": "",
            "contaDest.contaCorrentePK.nuConta": "",
            "contaDest.nmConta": "",
            "contadorcontaCorrenteMovimentacaoDest": "0",
            "contaDest.flTipoConta": "",
            "cliente.clientePK.cdCliente": "",
            "cliente.nmCliente": "",
            "contadorclienteDB": "0",

            "apropFin[0].status": "I",
            "apropFin[0].apropFinPK.nuLancamento": "",
            "apropFin[0].centroCusto.empreend.obra.tpNivelApropriacao": "4",
            "apropFin[0].centroCusto.empreend.tpRegistro": "1",
            "apropFin[0].empreendStr": "99999 - TESTE 1",
            "apropFin[0].apropFinPK.cdCentroCusto": "18",
            "apropFin[0].centroCusto.cdProjeto": "57",
            "apropFin[0].centroCusto.empreend.cdEmpreendView": "99999",
            "apropFin[0].centroCusto.empreend.nmEmpreend": "TESTE 1",
            "apropFin[0].planoFinStr": "2.32.20 - Tarifa Emiss�o de Boleto do Cliente",
            "apropFin[0].planoFin.cdContaMask": "2.32.20",
            "apropFin[0].apropFinPK.cdConta": "23220",
            "apropFin[0].planoFin.nmConta": "Tarifa Emiss�o de Boleto do Cliente",
            "apropFin[0].vlApropriado": "103,00",
            "apropFin[0].peApropriado": "100,000000000000",

            "apropObra[0].status": "I",
            "apropObra[0].apropObraPK.nuLancamento": "",
            "apropObra[0].apropObraPK.cdObra": "18",
            "apropObra[0].apropObraPK.cdUnidConstObra": "1",
            "apropObra[0].apropObraPK.nuVersao": "1",
            "apropObra[0].apropObraPK.nuSequencial": "9",
            "apropObra[0].planilhaOrc.unidConstObra.obra.empreend.nmEmpreend": "TESTE 1",
            "apropObra[0].planilhaOrc.unidConstObra.obra.empreend.cdEmpreendView": "99999",
            "apropObra[0].planilhaOrc.unidConstObra.unidConstObraPK.cdUnidConstObra": "1",
            "apropObra[0].planilhaOrc.unidConstObra.nmUnidConstObra": "HABITA��O",
            "apropObra[0].planilhaOrc.referencia": "00.000.000.001",
            "apropObra[0].planilhaOrc.dePlanilha": "Estaca Helice cont�nua",
            "apropObra[0].planilhaOrc.nmItem": "Estaca Helice cont�nua",
            "apropObra[0].planilhaOrc.cdTipoObra": "1",
            "apropObra[0].planilhaOrc.cdNivelPlanilha": "4",
            "apropObra[0].planilhaOrc.flBloqueadoApropriacao": "N",
            "apropObra[0].planilhaOrc.unidConstObra.obra.empreend.empreendStr": "99999 - TESTE 1",
            "apropObra[0].planilhaOrc.unidConstObra.unidConstObraStr": "1 - HABITA��O",
            "apropObra[0].planilhaOrc.planilhaOrcStr": "00.000.000.001 - Estaca Helice cont�nua",
            "apropObra[0].vlApropObra": "103,00",
            "apropObra[0].peApropObra": "100,000000000000",

            "entity.usuario.nmUsuario": "FL�VIO RYOICHI NIKKUNI",
            "entity.cdUsuario": "FNIKKUNI",
            "entity.usuarioAlt.nmUsuario": "",
            "entity.cdUsuarioAlt": "",
            "entity.dtCadastroComHora": "05/01/2026 - 15:35:30",
            "entity.dtAlteracaoComHora": "",
            "entity.cdOrigemStr": "Caixa e Bancos",
            "entity.status": "I",
            "entity.tpOperacao": "",
            "entity.flContabil": "",
            "entity.movCxaBcoPK.nuLancamento": "",
            "flFundoRotulo": "",
            "formatoSaidaDocumento": "",
            "cdLogoMarcaReport": ""

        }

        # print ("data2")

        # requests insert
        response = requests.post('https://habrasconstrutora.sienge.com.br/sienge/CXA/saveMovimento.do?origem=insert', cookies=self.cookie, headers=headers, data=data2)
        print(response.text)
        # with open("resposta{}.txt".format(datetime.now().strftime("%Y-%m-%d_%H-%M-%S")), "w", encoding="utf-8") as f:
        #     f.write(response.text)
        soup = BeautifulSoup(response.text, 'html.parser')
        elements = soup.find_all(class_='spwAlertaSucesso')
        return 1 if elements else 0
       
        





    def __exit__(self, *args):
        self.browser.close()
        pass




sienge_api = SiengeDriver()

agora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
nome_arquivo = f"log_{agora}.log"

logging.basicConfig(
    filename=nome_arquivo,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S"
)

logging.info("Aplicação iniciada")
# logging.warning("Algo inesperado aconteceu")
# logging.error("Erro detectado")



icondata= base64.b64decode(icon)
## The temp file is icon.ico
tempFile= "tempfile.tmp"
iconfile= open(tempFile,"wb")
## Extract the icon
iconfile.write(icondata)
iconfile.close()




class Application:
    def __init__(self, master=None):
        # self.flagcaixasantander = '2'
        self.master = master

        self.endabrir = ""
        self.endsalvar = ""

        self.label_empresa = tk.Label(self.master, text="Inserir empresa").pack()
        self.entry_empresa = tk.Entry(self.master, width=30)
        self.entry_empresa.pack()

        self.btn_buscarempresa = tk.Button(self.master, text="Buscar conta na empresa", command=self.buscar_contas_empresas)
        self.btn_buscarempresa.pack() 

        self.lbl_origem = tk.Label(self.master, text="Conta que sera lancada os valores")
        self.lbl_origem.pack()
        self.opcoes = ["selecione a empresa primeiro"]
        self.combo_selecionado = tk.StringVar()
        self.combo = ttk.Combobox(root, textvariable=self.combo_selecionado)
        self.combo['values'] = self.opcoes
        self.combo.pack()

        self.lbl_arquivo1 = tk.Label(self.master, text="Conta de destino se aplicacao, origem se resgate. Caso o lancamento seja aplicacao ou resgate. Funciona apenas para Santander.")
        self.lbl_arquivo1.pack()
        self.opcoes2 = ["selecione a empresa primeiro"]
        self.combo_selecionado2 = tk.StringVar()
        self.combo2 = ttk.Combobox(root, textvariable=self.combo_selecionado2)
        self.combo2['values'] = self.opcoes2
        self.combo2.pack()




        # self.opcoescc = ["selecione a empresa primeiro"]
        # self.combo_selecionadocc = tk.StringVar()
        # self.combocc = ttk.Combobox(root, textvariable=self.combo_selecionadocc)
        # self.combocc['values'] = self.opcoescc
        # self.combocc.pack()



        # self.btn_buscarcc = tk.Button(self.master, text="Buscar CC na empresa", command=self.buscar_cc_empresas)
        # self.btn_buscarcc.pack()         



        self.lbl_arquivo1 = tk.Label(self.master, text="")
        self.lbl_arquivo1.pack()


        self.btn_arquivo1 = tk.Button(self.master, text="Abrir o arquivo de extrato", command=self.selecionar_arquivo1)
        self.btn_arquivo1.pack()

        self.lbl_arquivo1 = tk.Label(self.master, text="")
        self.lbl_arquivo1.pack()

        # self.btn_arquivo2 = tk.Button(self.master, text="selecionar onde salvar o arquivo convertido (xlsx)", command=self.selecionar_arquivo2)
        # self.btn_arquivo2.pack()
        
        # self.lbl_arquivo2 = tk.Label(self.master, text="")
        # self.lbl_arquivo2.pack()

        self.btn_login = tk.Button(self.master, text="Fazer login", command=self.login)
        self.btn_login.pack()

        self.lbl_1 = tk.Label(self.master, text="")
        self.lbl_1.pack()

        exit_button = tk.Button(root, text="Enviar movimentos", command=self.enviar_mov)
        exit_button.pack()

        self.lbl_arquivo3 = tk.Label(self.master, text="")
        self.lbl_arquivo3.pack()

        exit_button_titulo = tk.Button(root, text="Enviar titulos", command=self.enviar_titulo)
        exit_button_titulo.pack()

        self.lbl_arquivo4 = tk.Label(self.master, text="")
        self.lbl_arquivo4.pack()

    def buscar_contas_empresas(self):
        # print(self.entry_empresa.get())
        # self.opcoes = ["frangob", "brócolisb", "laranjab"]

        # print(sienge_api.df_contas)
        # print(type(self.entry_empresa.get()))

        df_contas = sienge_api.df_contas[
            (sienge_api.df_contas["companyId"] == int(self.entry_empresa.get()))
        ]
        # print(df_contas)
        
        self.combo['values'] = df_contas["accountNumber"].tolist()
        self.combo2['values'] = df_contas["accountNumber"].tolist()

        # self.combo['values'] = ["frangob", "brócolisb", "laranjab"]

        # print(self.entry_empresa.get())
        # # self.opcoes = ["frangob", "brócolisb", "laranjab"]

    
        # df_cc = sienge_api.df_cc[
        #     (sienge_api.df_cc["cdempresaview"] == int(self.entry_empresa.get()))
        # ]
        # print(df_cc)
        
        # self.combocc['values'] = ((df_cc["cdempreendview"]).astype(str) + ' - ' + (df_cc["nmempreend"]).astype(str)).tolist()

        

    # def buscar_cc_empresas(self):
    #     print("a")





    def login(self):
        sienge_api.__enter__()
        sienge_api.extract_user_auth_token()

    def selecionar_arquivo1(self):
        end_arquivo = filedialog.askopenfilename()
        self.lbl_arquivo1.config(text=end_arquivo)
        self.endabrir = end_arquivo

        sienge_api.gen_df(filepath=end_arquivo)

        # print(sienge_api.df_extrato)

        # df = sienge_api.df_extrato
        # df.to_excel('dfextrato.xlsx')

    def incluir_valores_titulos_envia_caixa(self, row, historico, nome_historico, planofin_arg, conta_arg, df_cc, cdempresa, cdempresaview, nomeCC):


        

        valor = abs(row['Valor Lançamento'])
        data_lancamento = row['Data Lançamento'].strftime('%Y-%m-%d')
        # planofin = planofin_arg
        nudoc = str(data_lancamento.replace("-", "")) + str(historico) + "_" + str(row.name)
        # conta = conta_arg #self.combo_selecionado.get()
        # cdempresaview = cdempresaview #self.entry_empresa.get()

        filtrocc = df_cc.loc[df_cc['nmempreend'].str.contains(nomeCC, case=False, na=False), 'cdcentrocusto']
        filtroccview = df_cc.loc[df_cc['nmempreend'].str.contains(nomeCC, case=False, na=False), 'cdempreendview']

        if (not filtrocc.empty) or (cdempresaview == '6'): 
            # print('cdempresaview', cdempresaview, type(cdempresaview))
            if cdempresaview == '2':
                # print('cdempresaview', cdempresaview, type(cdempresaview))
                centrocusto = 593
                centrocustoview = 563
            elif cdempresaview == '6':
                # print('cdempresaview', cdempresaview, type(cdempresaview))
                centrocusto = 626
                centrocustoview = 587

            else:
                centrocustoview = filtroccview.iloc[0]
                centrocusto = filtrocc.iloc[0]

        # if not filtrocc.empty:
        #     centrocusto = filtrocc.iloc[0]
        #     # print('cdempresaview', cdempresaview, type(cdempresaview))
        #     if cdempresaview == '2':
        #         # print('cdempresaview', cdempresaview, type(cdempresaview))
        #         centrocusto = 593
        #         centrocustoview = 563
        #     else:
        #         centrocustoview = filtroccview.iloc[0]

        # print('filtros', centrocusto, centrocustoview)

        sienge_api.bill_data['documentIdentificationId'] = 'TAR'
        
        sienge_api.bill_data['debtorId'] = str(cdempresa)

        sienge_api.bill_data['issueDate'] = str(data_lancamento)
        sienge_api.bill_data['baseDate'] = str(data_lancamento)
        sienge_api.bill_data['dueDate'] = str(data_lancamento)
        sienge_api.bill_data['billDate'] = str(data_lancamento)

        sienge_api.bill_data['documentNumber'] = str(nudoc)

        sienge_api.bill_data['totalInvoiceAmount'] = str(valor)
        
        sienge_api.bill_data['budgetCategories'][0]['paymentCategoriesId'] = str(planofin_arg)
        sienge_api.bill_data['budgetCategories'][0]['costCenterId'] = str(centrocustoview)

        sienge_api.bill_data["notes"] = str(str(historico) + " " + str(data_lancamento) + " insercao automatizada")


        # print(sienge_api.bill_data)



        string_log = ("insercao_titulo: " + "banco = " + str(sienge_api.flagscaixasantander) +
        # ", conta = " + str(sienge_api.data2["entity.nuConta"]) + 
        ", empresa = " + str(sienge_api.bill_data["debtorId"]) + 
        ", credor = " + str(sienge_api.bill_data["creditorId"]) + 
        ", doc = " + str(sienge_api.bill_data["documentIdentificationId"]) + 
        ", nudoc = " + str(sienge_api.bill_data["documentNumber"]) + 
        ", data_issueDate = " + str(sienge_api.bill_data["issueDate"]) + 
        ", data_baseDate = " + str(sienge_api.bill_data["baseDate"]) + 
        ", data_dueDate = " + str(sienge_api.bill_data["dueDate"]) + 
        ", data_billDate = " + str(sienge_api.bill_data["billDate"]) + 
        ", numero doc = " + str(sienge_api.bill_data["documentNumber"]) + 
        ", valor = " + str(sienge_api.bill_data["totalInvoiceAmount"]) + 
        ", planofin = " + str(sienge_api.bill_data['budgetCategories'][0]['paymentCategoriesId']) + 
        ", centro de custo = " + str(sienge_api.bill_data['budgetCategories'][0]['costCenterId']) + 
        ", obs = " + str(sienge_api.bill_data["notes"]) 
        )

        # print(string_log)

        # sienge_api.upload_titulo(sienge_api.bill_data)

        if sienge_api.upload_titulo(sienge_api.bill_data) == 1:
            print(string_log, "SUCCESS")
            logging.info(string_log + " SUCCESS")
        else:
            print(string_log, "FAIL")
            logging.info(string_log + " FAIL")



    def incluir_valores_payload_envia_caixa(self, row, historico, nome_historico, planofin_arg, conta_arg, df_cc, cdempresa, cdempresaview, nomeCC):

        # if isinstance(historico, str) and nome_historico.lower() in historico.lower():
            valor = abs(row['Valor Lançamento'])
            data_lancamento = row['Data Lançamento'].strftime('%d/%m/%Y')
            planofin = planofin_arg
            nudoc = data_lancamento.replace("/", "")
            conta = conta_arg #self.combo_selecionado.get()
            cdempresaview = cdempresaview #self.entry_empresa.get()
            
            


            filtrocc = df_cc.loc[df_cc['nmempreend'].str.contains(nomeCC, case=False, na=False), 'cdcentrocusto']
            filtroccview = df_cc.loc[df_cc['nmempreend'].str.contains(nomeCC, case=False, na=False), 'cdempreendview']

            if not filtrocc.empty:
                centrocusto = filtrocc.iloc[0]
                # print('cdempresaview', cdempresaview, type(cdempresaview))
                if cdempresaview == '2':
                    # print('cdempresaview', cdempresaview, type(cdempresaview))
                    if conta == '13007707-8':
                        centrocusto = 436
                        centrocustoview = 414
                    elif conta == '13007714-0':
                        centrocusto = 431
                        centrocustoview = 409
                    elif conta == '13007715-7':
                        centrocusto = 430
                        centrocustoview = 408
                        
                    else:    
                        centrocusto = 593
                        centrocustoview = 563
                else:
                    centrocustoview = filtroccview.iloc[0]

                sienge_api.data2["apropFin[0].vlApropriado"] = valor
                sienge_api.data2["entity.dtMovimento"] = data_lancamento
                sienge_api.data2["apropFin[0].apropFinPK.cdConta"] = planofin
                sienge_api.data2["entity.nuDocumentoByOrigem"] = nudoc    
                sienge_api.data2["apropFin[0].apropFinPK.cdCentroCusto"] = centrocusto
                sienge_api.data2["entity.deComplHist"] = historico
                sienge_api.data2["entity.cdEmpresa"] = cdempresa
                sienge_api.data2["entity.nuConta"] = conta
                sienge_api.data2["entity.vlMovimento"] = valor

                string_log = ("banco = " + str(sienge_api.flagscaixasantander) +
                        ", conta = " + str(sienge_api.data2["entity.nuConta"]) + 
                        ", descricao = " + str(sienge_api.data2["entity.deComplHist"]) + 
                        ", valor = " + str(sienge_api.data2["entity.vlMovimento"]) + 
                        ", data_lanc = " + str(sienge_api.data2["entity.dtMovimento"]) + 
                        ", planofin = " + str(sienge_api.data2["apropFin[0].apropFinPK.cdConta"]) + 
                        ", centrocusto_cod_int = " + str(sienge_api.data2["apropFin[0].apropFinPK.cdCentroCusto"]) + ", centrocusto = " + str(centrocustoview) +
                        ", nudoc = " + str(sienge_api.data2["entity.nuDocumentoByOrigem"]) + 
                        ", empresa_cod_int = " + str(sienge_api.data2["entity.cdEmpresa"]) + ", empresa = " + str(cdempresaview)) 
                # print(string_log)

                if sienge_api.upload_movement(sienge_api.data2) == 1:
                    print(string_log, "SUCCESS")
                    logging.info(string_log + " SUCCESS")
                else:
                    print(string_log, "FAIL")
                    logging.info(string_log + " FAIL")


            else:
                centrocusto = 'nao encontrado'
                print( "banco = " + str(sienge_api.flagscaixasantander) + ", conta = " + str(conta) + ", descricao = " + historico + ", valor = " + str(abs(valor)) + ", data_lanc = " + data_lancamento + ", planofin = " + str(planofin) + ", centrocusto = " + str(centrocusto) + ", nudoc = " + nudoc + ", empresa =" + cdempresaview, "FAIL")
                logging.info("banco = " + str(sienge_api.flagscaixasantander) + ", conta = " + str(conta) + ", descricao = " + historico + ", valor = " + str(abs(valor)) + ", data_lanc = " + data_lancamento + ", planofin = " + str(planofin) + ", centrocusto = " + str(centrocusto) + ", nudoc = " + nudoc + ", empresa =" + cdempresaview, "FAIL")


# 13007707-8 - Bresser
# 414 - RESIDENCIAL BRESSER XIV (GASTOS ADMINISTRATIVOS)
 
 
# 13007714-0 - SANTO ANGELO
# 409 - SANTO ÂNGELO (GASTOS ADMINISTRATIVOS)
 
# 13007715-7 SÃO DIONISIO
# 408 - SÃO DIONÍSIO (GASTOS ADMINISTRATIVOS)










    def incluir_valores_payload_envia_santander(self, row, historico, nome_historico, planofin_arg, conta_arg, df_cc, cdempresa, cdempresaview, nomeCC):

        valor = abs(row['Valor (R$)'])
        data_lancamento = row['Data'] #.strftime('%d/%m/%Y')
        planofin = planofin_arg
        nudoc = data_lancamento.replace("/", "")
        conta = conta_arg #self.combo_selecionado.get()
        cdempresaview = cdempresaview #self.entry_empresa.get()
        

        filtrocc = df_cc.loc[df_cc['nmempreend'].str.contains(nomeCC, case=False, na=False), 'cdcentrocusto']
        filtroccview = df_cc.loc[df_cc['nmempreend'].str.contains(nomeCC, case=False, na=False), 'cdempreendview']

        if (not filtrocc.empty) or (cdempresaview == '6'):
            
            # print('cdempresaview', cdempresaview, type(cdempresaview))
            if cdempresaview == '2':
                # print('cdempresaview 2 dentro', cdempresaview, type(cdempresaview))
                # print('conta 2 dentro ', conta, type(conta))
                if  conta == '13007707-8':
                    centrocusto = 436
                    centrocustoview = 414
                elif conta == '13007714-0':
                    centrocusto = 431
                    centrocustoview = 409
                elif conta == '13007715-7':
                    centrocusto = 430
                    centrocustoview = 408
                else:
                    centrocusto = 593
                    centrocustoview = 563
            elif cdempresaview == '6':
                # print('cdempresaview', cdempresaview, type(cdempresaview))
                centrocusto = 593
                centrocustoview = 563 
            else:
                centrocustoview = filtroccview.iloc[0]
                centrocusto = filtrocc.iloc[0]

            sienge_api.data2["apropFin[0].vlApropriado"] = valor
            sienge_api.data2["entity.dtMovimento"] = data_lancamento
            sienge_api.data2["apropFin[0].apropFinPK.cdConta"] = planofin
            sienge_api.data2["entity.nuDocumentoByOrigem"] = nudoc    
            sienge_api.data2["apropFin[0].apropFinPK.cdCentroCusto"] = centrocusto
            sienge_api.data2["entity.deComplHist"] = historico
            sienge_api.data2["entity.cdEmpresa"] = cdempresa
            sienge_api.data2["entity.nuConta"] = conta
            sienge_api.data2["entity.vlMovimento"] = valor

            string_log = ("banco = " + str(sienge_api.flagscaixasantander) +
                    ", conta = " + str(sienge_api.data2["entity.nuConta"]) + 
                    ", descricao = " + str(sienge_api.data2["entity.deComplHist"]) + 
                    ", valor = " + str(sienge_api.data2["entity.vlMovimento"]) + 
                    ", data_lanc = " + str(sienge_api.data2["entity.dtMovimento"]) + 
                    ", planofin = " + str(sienge_api.data2["apropFin[0].apropFinPK.cdConta"]) + 
                    ", centrocusto_cod_int = " + str(sienge_api.data2["apropFin[0].apropFinPK.cdCentroCusto"]) + ", centrocusto = " + str(centrocustoview) +
                    ", nudoc = " + str(sienge_api.data2["entity.nuDocumentoByOrigem"]) + 
                    ", empresa_cod_int = " + str(sienge_api.data2["entity.cdEmpresa"]) + ", empresa = " + str(cdempresaview)) 
            # print(string_log)

            if sienge_api.upload_movement(sienge_api.data2) == 1:
                print(string_log, "SUCCESS")
                logging.info(string_log + " SUCCESS")
            else:
                print(string_log, "FAIL")
                logging.info(string_log + " FAIL")


        else:
            centrocusto = 'nao encontrado'
            print( "banco = " + str(sienge_api.flagscaixasantander) + ", conta = " + str(conta) + ", descricao = " + historico + ", valor = " + str(abs(valor)) + ", data_lanc = " + data_lancamento + ", planofin = " + str(planofin) + ", centrocusto = " + str(centrocusto) + ", nudoc = " + nudoc + ", empresa =" + cdempresaview, "FAIL")
            logging.info("banco = " + str(sienge_api.flagscaixasantander) + ", conta = " + str(conta) + ", descricao = " + historico + ", valor = " + str(abs(valor)) + ", data_lanc = " + data_lancamento + ", planofin = " + str(planofin) + ", centrocusto = " + str(centrocusto) + ", nudoc = " + nudoc + ", empresa =" + cdempresaview, "FAIL")


    def incluir_valores_payload_envia_santander_transferencia(self, row, historico, nome_historico, planofin_arg, conta_arg, df_cc, cdempresa, cdempresaview, nomeCC, contadest_arg):

        valor = abs(row['Valor (R$)'])
        data_lancamento = row['Data'] #.strftime('%d/%m/%Y')
        planofin = planofin_arg
        print(data_lancamento)
        nudoc = data_lancamento.replace("/", "")
        conta = conta_arg #self.combo_selecionado.get()
        contadest = contadest_arg
        cdempresaview = cdempresaview #self.entry_empresa.get()
        

        filtrocc = df_cc.loc[df_cc['nmempreend'].str.contains(nomeCC, case=False, na=False), 'cdcentrocusto']
        filtroccview = df_cc.loc[df_cc['nmempreend'].str.contains(nomeCC, case=False, na=False), 'cdempreendview']

        # print("*"*50, filtrocc, cdempresaview)

        if (not filtrocc.empty) or (cdempresaview == '6'):
            
            # print('cdempresaview', cdempresaview, type(cdempresaview))
            if cdempresaview == '2':
                # print('cdempresaview', cdempresaview, type(cdempresaview))
                centrocusto = 593
                centrocustoview = 563
            elif cdempresaview == '6':
                # print('cdempresaview', cdempresaview, type(cdempresaview))
                centrocusto = 626
                centrocustoview = 587

            else:
                centrocustoview = filtroccview.iloc[0]
                centrocusto = filtrocc.iloc[0]

            # sienge_api.data3["apropFin[0].vlApropriado"] = valor

            sienge_api.data3["entity.dtMovimento"] = data_lancamento
            # sienge_api.data3["apropFin[0].apropFinPK.cdConta"] = planofin
            sienge_api.data3["entity.nuDocumentoByOrigem"] = nudoc    
            # sienge_api.data3["apropFin[0].apropFinPK.cdCentroCusto"] = centrocusto
            sienge_api.data3["entity.deComplHist"] = historico
            sienge_api.data3["entity.cdEmpresa"] = cdempresa
            sienge_api.data3["entity.nuConta"] = conta
            sienge_api.data3["entity.vlMovimento"] = valor

            sienge_api.data3["empresaDest.empresaPK.cdEmpresa"] = cdempresa
            sienge_api.data3["contaDest.contaCorrentePK.nuConta"] = contadest




            string_log = ("banco = " + str(sienge_api.flagscaixasantander) +
                    ", conta = " + str(sienge_api.data3["entity.nuConta"]) + 
                    ", descricao = " + str(sienge_api.data3["entity.deComplHist"]) + 
                    ", valor = " + str(sienge_api.data3["entity.vlMovimento"]) + 
                    ", data_lanc = " + str(sienge_api.data3["entity.dtMovimento"]) + 
                    ", empresa_destino = " + str(sienge_api.data3["empresaDest.empresaPK.cdEmpresa"]) +
                    ", conta_destino = " + str(sienge_api.data3["contaDest.contaCorrentePK.nuConta"]) +
                    # ", planofin = " + str(sienge_api.data3["apropFin[0].apropFinPK.cdConta"]) + 
                    # ", centrocusto_cod_int = " + str(sienge_api.data3["apropFin[0].apropFinPK.cdCentroCusto"]) + ", centrocusto = " + str(centrocustoview) +
                    ", nudoc = " + str(sienge_api.data3["entity.nuDocumentoByOrigem"]) + 
                    ", empresa_cod_int = " + str(sienge_api.data3["entity.cdEmpresa"]) + ", empresa = " + str(cdempresaview)) 
            # print(string_log)

            if sienge_api.upload_movement(sienge_api.data3) == 1:
                print(string_log, "SUCCESS")
                logging.info(string_log + " SUCCESS")
            else:
                print(string_log, "FAIL")
                logging.info(string_log + " FAIL")


        else:
            centrocusto = 'nao encontrado'
            print( "banco = " + str(sienge_api.flagscaixasantander) + ", conta = " + str(conta) + ", descricao = " + historico + ", valor = " + str(abs(valor)) + ", data_lanc = " + data_lancamento + ", planofin = " + str(planofin) + ", centrocusto = " + str(centrocusto) + ", nudoc = " + nudoc + ", empresa =" + cdempresaview, "FAIL")
            logging.info("banco = " + str(sienge_api.flagscaixasantander) + ", conta = " + str(conta) + ", descricao = " + historico + ", valor = " + str(abs(valor)) + ", data_lanc = " + data_lancamento + ", planofin = " + str(planofin) + ", centrocusto = " + str(centrocusto) + ", nudoc = " + nudoc + ", empresa =" + cdempresaview, "FAIL")

        # self.data3 = {

        #     "entity.cdEmpresa": "15",
        #     "entity.nuConta": "0000000103",
        #     "entity.dtMovimento": "22/01/2026",
        #     "entity.cdOperacao": "4",
        #     "contadoroperacao": "0",
        #     "entity.operacao.flApropriacao": "N",
        #     "entity.cdHistoricoPadrao": "16",
        #     "contadorhistPadrao": "0",
        #     "entity.cdDocumentoByOrigem": "AV",
        #     "entity.documentoByOrigem.flFiscal": "N",
        #     "entity.nuDocumentoByOrigem": "22012026",
        #     "contadoroperacaoCtb": "0",
        #     "entity.operacaoCtb.cdSistemaCtb": "2",
        #     "paramUsaRegraCtb": "N",
        #     "entity.vlMovimento": "100,00",
        #     "contadorcredorDB": "0",
        #     "contadorempresaDestDB": "0",
        #     "empresaDest.empresaPK.cdEmpresa": "13",
        #     "contaDest.contaCorrentePK.nuConta": "0000000019",
        #     "contadorcontaCorrenteMovimentacaoDest": "0",
        #     # "contaDest.flTipoConta": "B", #
        #     "contadorclienteDB": "0",
        #     "entity.cdOrigemStr": "Caixa e Bancos",
        #     "entity.status": "I",
        # }

    def enviar_titulo(self):
        print("enviar_titulo")
        df = sienge_api.df_extrato

        df_cc = sienge_api.df_cc[(sienge_api.df_cc["cdempresaview"] == int(self.entry_empresa.get()))]

        cdempresa = int(self.entry_empresa.get())

        if sienge_api.flagscaixasantander == 'caixa':

            for index, row in df.iterrows():
                historico = row['Histórico']
                if isinstance(historico, str) and 'TCCMO'.lower() in historico.lower():
                    # self.incluir_valores_titulos_envia_caixa(row, cdempresa)
                    self.incluir_valores_titulos_envia_caixa(row, historico, 'TCCMO', 23217, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')
                if isinstance(historico, str) and 'TCCAV'.lower() in historico.lower():
                    # self.incluir_valores_titulos_envia_caixa(row, cdempresa)
                    self.incluir_valores_titulos_envia_caixa(row, historico, 'TCCAV', 23217, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')





    def enviar_mov(self):
        print("enviar_mov")
        df = sienge_api.df_extrato

        df_cc = sienge_api.df_cc[(sienge_api.df_cc["cdempresaview"] == int(self.entry_empresa.get()))]

        cdempresa = sienge_api.df_empresa.loc[sienge_api.df_empresa['cdempresaview'] == int(self.entry_empresa.get()), 'cdempresa'].iloc[0]

        # print(cdempresa)

        print(sienge_api.flagscaixasantander)

        if sienge_api.flagscaixasantander == 'caixa':

            for index, row in df.iterrows():
                historico = row['Histórico']
                # print('out', historico)
                if isinstance(historico, str) and 'DEB TARIFA'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_caixa(row, historico, 'DEB TARIFA', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')
                elif isinstance(historico, str) and 'MENSALIDADE CESTA SERVICO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_caixa(row, historico, 'MENSALIDADE CESTA SERVICO', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')
                elif isinstance(historico, str) and 'COB BX 063'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_caixa(row, historico, 'COB BX 063', 23220, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'COMERCIAL')
                elif isinstance(historico, str) and 'COB ALT055'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_caixa(row, historico, 'COB ALT055', 23220, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'COMERCIAL')
                elif isinstance(historico, str) and 'TARIFA MANUTENCAO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_caixa(row, historico, 'TARIFA MANUTENCAO', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

               
                # TARIFA MANUTENCAO CONTA A
                # TCCAV TCCMO 23217 credor 925 documento REC data emissao, data contabil vencimento no extrato 
                # self.incluir_valores_payload_envia(row, historico, 'MENSALIDADE', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                # self.incluir_valores_payload_envia(row, historico, 'COB BX 063', 23220, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'COMERCIAL')
                                
                # self.incluir_valores_payload_envia(row, historico, 'COB ALT055', 23220, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'COMERCIAL')

        if sienge_api.flagscaixasantander == 'santander':
            print ("santander \n", df)
            for index, row in df.iterrows():
                historico = row['Histórico']
                # print(historico)
                if isinstance(historico, str) and 'TAR PIX'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TAR PIX', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')


                elif isinstance(historico, str) and 'TARIFA PAGFOR'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TARIFA PAGFOR', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'TARIFA PIX'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TARIFA PIX', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'JUROS DE MORA'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'JUROS DE MORA', 23205, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'MULTA MORATORIA'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'MULTA MORATORIA', 23205, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'TARIFA MENSALIDADE'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TARIFA MENSALIDADE', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'TAR PAGTO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TAR PAGTO', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'TAR EXTRATO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TAR EXTRATO', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')



                elif isinstance(historico, str) and 'TAR EMISSAO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TAR EMISSAO', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'TARIFA MANUTENCAO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TARIFA MANUTENCAO', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')


                elif isinstance(historico, str) and 'SEGURO CHEQUE'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'SEGURO CHEQUE', 23211, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'JUROS SALDO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'JUROS SALDO', 23205, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'IOF IMPOSTO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'IOF IMPOSTO', 23213, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'IOF ADICIONAL'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'IOF ADICIONAL', 23213, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO')

                elif isinstance(historico, str) and 'TAR REG TIT COB RAPIDA'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander(row, historico, 'TAR REG TIT COB RAPIDA', 23220, self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'COMERCIAL')


                if isinstance(historico, str) and 'APLICACAO'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander_transferencia(row, historico, 'APLICACAO', 'sem_planofin', self.combo_selecionado.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO', self.combo_selecionado2.get())

                elif isinstance(historico, str) and 'RESGATE'.lower() in historico.lower():
                    self.incluir_valores_payload_envia_santander_transferencia(row, historico, 'RESGATE', 'semplanofin', self.combo_selecionado2.get(), df_cc, cdempresa, self.entry_empresa.get(), 'GASTO', self.combo_selecionado.get())


# 23220 Tarifa Emissão de Boleto do Cliente







    # def selecionar_arquivo2(self):
    #     print(self.combo_selecionado.get())

    # def saireconverter(self):
    #     if (self.endabrir == '' or self.endsalvar == ''):
    #        self.lbl_arquivo3.config(text='Selecione o arquivo para abrir e local para salvar') 
    #     else:
    #         root.quit()


root = tk.Tk()
app = Application(master=root)
app.master.title("Inserir taxas")
app.master.geometry("900x600")

root.iconbitmap(tempFile)
os.remove(tempFile)

root.mainloop()




# sienge_api.__enter__()
# sienge_api.extract_user_auth_token()

# print(sienge_api.upload_movement())




# sienge_api.gen_df_empresas()

# filepath = 'teste.xls'
# sienge_api.gen_df(filepath)





 

