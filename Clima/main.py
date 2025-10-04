from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import urllib.parse
import time
import os
from datetime import datetime
import json

# ===== CONFIGURAÇÃO DO CHROME DRIVER =====
chromedriver_path = r"C:\Users\gyan1\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe"  # seu caminho
assert os.path.exists(chromedriver_path), "chromedriver não encontrado!"

chrome_options = Options()
chrome_options.add_argument("--headless")  # rodar em segundo plano
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")

service = Service(executable_path=chromedriver_path)

# ===== FUNÇÃO PARA BUSCAR CLIMA DETALHADO =====
def buscar_clima_detalhado(cidade):
    cidade_url = urllib.parse.quote(cidade)
    url = f"http://wttr.in/{cidade_url}?format=j1"  # JSON detalhado

    try:
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.get(url)
        time.sleep(2)  # esperar carregar
        
        # O wttr.in retorna JSON dentro do <pre>
        pre_tag = driver.find_element(By.TAG_NAME, "pre")
        dados = json.loads(pre_tag.text)

        print(f"\n=== Previsão do tempo para {cidade} ===\n")
        
        # Pega os próximos 3 dias
        for dia in dados["weather"][:3]:
            data_original = dia["date"]  # formato yyyy-mm-dd
            data_formatada = datetime.strptime(data_original, "%Y-%m-%d").strftime("%d/%m/%Y")
            
            max_temp = dia["maxtempC"]
            min_temp = dia["mintempC"]
            hum = dia["hourly"][0]["humidity"]  # primeiro horário do dia
            chance_chuva = dia["hourly"][0]["chanceofrain"]  # primeiro horário do dia

            print(f"Data: {data_formatada}")
            print(f"Temperatura Máx.: {max_temp}°C | Mín.: {min_temp}°C")
            print(f"Umidade: {hum}% | Chance de chuva: {chance_chuva}%")
            print("-" * 40)

    except Exception as e:
        print(f"Erro ao buscar clima: {e}")
    finally:
        driver.quit()

# ===== MENU SIMPLES =====
def menu():
    while True:
        print("==== Previsão do Tempo ====")
        print("1. Buscar clima por cidade")
        print("2. Sair")
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            cidade = input("Digite o nome da cidade: ").strip()
            if cidade:
                buscar_clima_detalhado(cidade)
            else:
                print("Cidade inválida!\n")
        elif escolha == "2":
            print("Saindo...")
            break
        else:
            print("Opção inválida!\n")

if __name__ == "__main__":
    menu()
