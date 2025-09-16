# Passo a passo do projeto
# Passo 1: Entrar no sistema da empresa 
    # https://dlp.hashtagtreinamentos.com/python/intensivao/login

import pyautogui
import time
import pandas as pd

pyautogui.PAUSE=0.5

#abrir o chrome
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

#abrir o site da hashtag
site = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.write(site)
pyautogui.press("enter")

#pausa de 3 segundos
time.sleep(3)

#fazer o login
pyautogui.click(x=692, y=373)
#preenche o e-mail
pyautogui.write("andersonkall@gmail.com")
pyautogui.press("tab")
# preenche a senha
pyautogui.write("senha")
pyautogui.press("tab")
pyautogui.press("enter")

# espera de 3 segundos
time.sleep(3)

# importar base de dados
tabela = pd.read_csv("produtos.csv")

# 4 cadastrar 1 produto
#pyautogui.click(x=680, y=261)

# 5 For para cadastrar
for linha in tabela.index:
    pyautogui.click(x=680, y=261)

    pyautogui.write(str(tabela.loc[linha, "codigo"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")

    obs = tabela.loc[linha, "obs"]
    if not pd.isna:
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter")

pyautogui.scroll(5000)