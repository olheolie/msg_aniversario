"""
Automação de Bot de mensagem de aniversário no wpp
"""
# Descrever os papssos manuais e dps transformar em código

import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
from time import sleep
from urllib.parse import quote # me permite formatar  links para envios em lilnks especiais
#Ler planilha e guardar informações sobre nome, telefone e data de aniversário


driver = webdriver.Chrome()
driver.get('https://web.whatsapp.com/')
sleep(30)

workbook = openpyxl.load_workbook('Clientes.xlsx')
pagina_clientes = workbook['Planilha1'] # aqui a gente coloca o nome da página que está a planilha

for linha in pagina_clientes.iter_rows(min_row=2): #min_row - determina a partirr de qual linha ele vai ler os dados. 
    #nome, telefone, aniversario
    nome = linha[0].value
    aniversario = linha[1].value.strftime('%d/%m') # para formatar datas eu posso colocar .strftime('%d/%m/%y')
    telefone = linha[2].value 
    hoje = datetime.now().strftime('%d/%m')
    mensagem= f'Olá {nome}, nós desejamos a você um feliz aniversário!'
    # print(nome, telefone, aniversario)

    if aniversario == hoje:
        
    # Criar links personalizados do whatsapp e enviar mensagens para cada cliente com base nos dados da planilha
        link_mensagem_wpp = f'https://web.whatsapp.com/send?phone={telefone}&text={quote(mensagem)}'
        driver.get(link_mensagem_wpp)
        sleep(10)
        meu_xpath = '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[4]/div/span/button'
        try:
            botão = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, meu_xpath))
                )
            botão.click()
            sleep(5)
            driver.quit()
            print('mensagem enviada com sucesso')
        except:
            print(f'Não foi possível enviar mensagem para {nome}')
            sleep(10)
            driver.quit()
            with open('erros.csv', 'a', newline='', encoding='utf-8') as arquivo:
                arquivo.write(f'{nome}, {telefone}')
            
    
