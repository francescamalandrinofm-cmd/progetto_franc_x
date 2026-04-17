from lib.loader import load_csv
#carichiamo un file csv
from lib.statistiche import stat_describe
from lib.grafici import plot_istogramma, plot_heatmap

#nel main andiamo ad indicare il path dei file da caricare
def main():
    path="dati\heart_cleveland_upload.csv"
    load_csv(path)
    df=load_csv(path)
    stat_describe(df)
    plot_istogramma(df,'chol')
    plot_heatmap(df)


#solo nel main 
if __name__ == '__main__':
    main()
