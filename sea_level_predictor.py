import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data from file
    # Aqui os dados estão sendo lidos por um arquivo CSV
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    # Aqui o gráfico está sendo criado
    # Utiliza-se matplotlib para gerar o grafico de dispersão
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit
    # Aqui a primeira linha de maior ajuste está sendo criada
    line1 = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Gera o valor de X verificando o valor mínimo do ano de dados até 2050
    x1 = np.arange(df['Year'].min(),2051, 1)

    # Gera o valor de Y usando a equaçao da reta
    y1 = x1*line1.slope + line1.intercept

    # Faz o plot da linha
    plt.plot(x1,y1)

    # Create second line of best fit
    # Aqui a segunda linha de maior ajuste está sendo criada
    # Usa apenas os dados a partir do ano 2000
    df_2000 = df[df['Year'] >= 2000]

    # Faz a regressão linear usando os dados de 2000
    line2 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])

    # Gera o valor de X verificando o valor mínimo do ano de dados até 2050
    x2 = np.arange(2000,2051,1)

    # Gera o valor de Y usando a equaçao da reta
    y2 = x2*line2.slope + line2.intercept

    # Faz o plot da linha
    plt.plot(x2,y2)

    # Add labels and title
    # Aqui os titulos dos eixos estão sendo adicionados
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()