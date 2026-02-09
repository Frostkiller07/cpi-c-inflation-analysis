import pandas as pd
from .config import Config

def run_analysis(cfg: Config):
    print("Running analysis...")

    df = pd.read_csv(cfg.CLEAN_CSV)
    df["yoy_change"] = df["cpi_c_inflation"].diff()

    summary = {
        "Years Covered": f"{df.iloc[0]['financial_year']} – {df.iloc[-1]['financial_year']}",
        "Average Inflation (%)": round(df["cpi_c_inflation"].mean(), 2),
        "Maximum Inflation (%)": df["cpi_c_inflation"].max(),
        "Minimum Inflation (%)": df["cpi_c_inflation"].min(),
        "Highest Inflation Year": df.loc[df["cpi_c_inflation"].idxmax(), "financial_year"],
        "Lowest Inflation Year": df.loc[df["cpi_c_inflation"].idxmin(), "financial_year"]
    }

    return df, summary
