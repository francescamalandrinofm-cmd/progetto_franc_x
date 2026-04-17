import pandas as pd
#metodo per la statistica di base
# #vuole in ingresso un dataframe e restituisce la statistica di base

def stat_describe(df):
    #usiamo il metodo describe di pandas per ottenere la statistica di base
    print(df.describe())