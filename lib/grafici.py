import matplotlib.pyplot as plt
import seaborn as sns

#istogramma dei valori di una colonna
def plot_istogramma(df, colonna):
    plt.figure(figsize=(10,6))
    sns.histplot(df[colonna], bins=30, kde=True)
    plt.title(f'Frequenze dei valori di {colonna}')
    plt.xlabel(colonna)
    plt.ylabel('Frequenza')
    plt.tight_layout()
    plt.show()

#matrice di correlazione
def plot_heatmap(df):
    corr=df.corr()
    plt.figure(figsize=(12,10))
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
    plt.title('Matrice di Correlazione')
    plt.tight_layout()
    plt.show()