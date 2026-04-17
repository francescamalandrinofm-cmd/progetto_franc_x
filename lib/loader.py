#inseriamo alcuni metodi per caricare files
#per esempio metodo per caricare un file csv
#si importa pandas
import pandas as pd
#metodo per caricare un file csv
def load_csv(file_path):
    #carichiamo il file csv usando pandas
    return pd.read_csv(file_path)

#metodo per caricare un excel
def load_excel(file_path):
    #carichiamo il file excel usando pandas
    return pd.read_excel(file_path)

