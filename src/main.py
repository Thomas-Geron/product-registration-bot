import pyautogui
import time
import pandas as pd

pyautogui.PAUSE = 0.7

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# acessar sistema
pyautogui.write("https://exemplo.com/") #website link
pyautogui.press("enter")

time.sleep(3)

pyautogui.click(x=753, y=363)

pyautogui.write("freeman8250@uorak.com") #your email

pyautogui.press("tab")

pyautogui.write("sua senha") #your password

pyautogui.click(x=971, y=529)

time.sleep(3)

tabela = pd.read_csv("data/produtos.csv")

print(tabela)

for linha in tabela.index:

    pyautogui.click(x=779, y=252)

    codigo = tabela.loc[linha, "codigo"]

    pyautogui.write(str(codigo))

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

    if not pd.isna(obs):
        pyautogui.write(str(obs))
    
    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(5000)