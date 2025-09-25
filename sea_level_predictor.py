import os
import io
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

DATA_FILE = "epa-sea-level.csv"
DATA_URLS = [
    "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-sea-level-predictor/master/epa-sea-level.csv",
    "https://raw.githubusercontent.com/plotly/datasets/master/sea-level.csv",
]

def _ensure_dataset(path=DATA_FILE):
    if os.path.exists(path):
        return path
    try:
        import requests  # type: ignore
    except Exception:
        return path
    for url in DATA_URLS:
        try:
            r = requests.get(url, timeout=20)
            r.raise_for_status()
            with open(path, "wb") as f:
                f.write(r.content)
            return path
        except Exception:
            continue
    return path

def import_data():
    _ensure_dataset(DATA_FILE)
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(
            f"Dataset '{DATA_FILE}' não encontrado. Coloca o ficheiro na pasta do projeto ou corre com internet para descarregar automaticamente."
        )
    df = pd.read_csv(DATA_FILE)
    return df

def draw_plot():
    # Import data
    df = import_data()

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit (all data)
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = pd.Series(range(int(df['Year'].min()), 2051))
    line_all = res_all.slope * years_all + res_all.intercept
    ax.plot(years_all, line_all)

    # Create second line of best fit (from 2000)
    df_2000 = df[df['Year'] >= 2000]
    res_2000 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    years_2000 = pd.Series(range(2000, 2051))
    line_2000 = res_2000.slope * years_2000 + res_2000.intercept
    ax.plot(years_2000, line_2000)

    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')

    fig.tight_layout()
    fig.savefig('sea_level_plot.png')
    return fig
