import pyautogui
import time

pyautogui.PAUSE = 1
pyautogui.FAILSAFE = True
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"


pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")

time.sleep(3)

pyautogui.press("tab")
pyautogui.write("seuemail@gmail.com")

pyautogui.press("tab")
pyautogui.write("suasenhaaqui")

pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(2)

import pandas as pd

tabela = pd.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:

    pyautogui.click(x=849, y=385)
    codigo = tabela.loc[linha,"codigo"]

    pyautogui.write(str(codigo),interval=0.08)

    pyautogui.press("tab")
    marca = str (tabela.loc[linha,"marca"])
    pyautogui.write(marca)

    pyautogui.press("tab")
    tipo = str (tabela.loc[linha,"tipo"])
    pyautogui.write(tipo)

    pyautogui.press("tab")
    categoria = str (tabela.loc[linha,"categoria"])
    pyautogui.write(categoria)

    pyautogui.press("tab")
    preco_unitario = str (tabela.loc[linha,"preco_unitario"])
    pyautogui.write(preco_unitario)

    pyautogui.press("tab")
    custo = str (tabela.loc[linha,"custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = str (tabela.loc[linha,"obs"])
    if obs != "nan":
     pyautogui.write(obs) 

    pyautogui.press("tab")
    pyautogui.press("enter")
    
    pyautogui.scroll(5000)


