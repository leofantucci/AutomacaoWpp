from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from dadosTabela import clientes_devendo
from dadosTabela import mensagemCobranca
from dadosTabela import mostrarClientesDevendo
import time

def enviarMensagemCobranca(barra_mensagem, id_cliente):
    barra_mensagem.click()
    barra_mensagem.send_keys(mensagemCobranca(id_cliente))
    #barra_mensagem.send_keys(Keys.ENTER)

def buscarBarraPesquisa():
    barra_pesquisa = WebDriverWait(driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@role='textbox'][@aria-label='Pesquisar ou começar uma nova conversa']"))
    )
    return barra_pesquisa

def buscarBarraMensagem():
    barra_mensagem = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[@role='textbox'][@aria-placeholder='Digite uma mensagem']"))
    )    
    return barra_mensagem
    
options = Options()

# perfil próprio do selenium
options.add_argument(r"--user-data-dir=C:\Users\leofa\selenium_profile")

driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://web.whatsapp.com")

print("Aguardando carregar o WhatsApp...")
mostrarClientesDevendo()
num_cliente = int(input("Escolha o n° do cliente a ser contatado: "))#Posição vetor

try:
    barra_pesquisa = buscarBarraPesquisa()
    barra_pesquisa.click()
    barra_pesquisa.send_keys(clientes_devendo.loc[num_cliente].Cliente)
    time.sleep(2)
    barra_pesquisa.send_keys(Keys.ENTER)

    barra_mensagem = buscarBarraMensagem()
    enviarMensagemCobranca(barra_mensagem, num_cliente);
    

except Exception as e:
    print("Erro:", e)

input("Pressione ENTER para fechar")
driver.quit()