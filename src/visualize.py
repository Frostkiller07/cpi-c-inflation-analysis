import matplotlib.pyplot as plt
import pandas as pd
from .config import Config

def generate_plots(df: pd.DataFrame, cfg: Config):
    cfg.FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    print("Generating plots...")

    plt.figure()
    plt.plot(df["financial_year"], df["cpi_c_inflation"], marker="o")
    plt.xticks(rotation=45)
    plt.xlabel("Financial Year")
    plt.ylabel("CPI-C Inflation (%)")
    plt.title("Retail Inflation Trend (CPI-C)")
    plt.tight_layout()
    plt.savefig(cfg.FIGURES_DIR / "inflation_trend.png")
    plt.close()

    plt.figure()
    plt.bar(df["financial_year"], df["yoy_change"])
    plt.xticks(rotation=45)
    plt.xlabel("Financial Year")
    plt.ylabel("YoY Change (%)")
    plt.title("Year-on-Year CPI-C Inflation Change")
    plt.tight_layout()
    plt.savefig(cfg.FIGURES_DIR / "yoy_change.png")
    plt.close()

    print("Plots saved successfully.")
