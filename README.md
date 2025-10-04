## Previsão do Tempo com Selenium

Este projeto em Python permite consultar a previsão do tempo de uma cidade usando o serviço wttr.in. A previsão inclui temperatura máxima, mínima, umidade e chance de chuva para os próximos 3 dias.

O script utiliza Selenium para acessar o JSON do wttr.in de forma automatizada.

## Pré-requisitos

Python 3.8 ou superior

Google Chrome
 instalado

ChromeDriver
 compatível com sua versão do Chrome

Bibliotecas Python:

    pip install selenium


## Configuração do ChromeDriver

No script previsao_tempo.py, altere a linha abaixo para o caminho correto do seu ChromeDriver:

    chromedriver_path = r"C:\Users\gyan1\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe"


Certifique-se de que o arquivo existe no caminho que voce selecionou.

## Como usar

Execute o script:

    python main.py


## O menu será exibido:

    ==== Previsão do Tempo ====
    1. Buscar clima por cidade
    2. Sair
    Escolha uma opção:


Escolha 1 para buscar o clima e digite o nome da cidade:

Digite o nome da cidade: Taguatinga, DF


## O script retornará algo como:

    === Previsão do tempo para Taguatinga, DF ===
    
    Data: 03/10/2025
    Temperatura Máx.: 30°C | Mín.: 20°C
    Umidade: 60% | Chance de chuva: 10%
    ----------------------------------------
    Data: 04/10/2025
    Temperatura Máx.: 29°C | Mín.: 19°C
    Umidade: 65% | Chance de chuva: 15%
    ----------------------------------------
    Data: 05/10/2025
    Temperatura Máx.: 28°C | Mín.: 18°C
    Umidade: 70% | Chance de chuva: 20%
    ----------------------------------------


Escolha 2 no menu para sair.

## Observações

A previsão é limitada aos próximos 3 dias, pois o wttr.in fornece apenas previsão de curto prazo.

O script roda em modo headless (sem abrir o navegador), mas é possível remover a opção --headless para depuração visual.

Requer conexão com a internet.

## Dependências

Selenium

Google Chrome

ChromeDriver compatível
