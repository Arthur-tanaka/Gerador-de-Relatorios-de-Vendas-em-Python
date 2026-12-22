import pandas as pd

def carregar_csv(caminho_arquivo):
    df = pd.read_csv(caminho_arquivo)
    return df
