import pandas as pd
from .config import Config

def clean_dataframe(df_raw: pd.DataFrame) -> pd.DataFrame:
    print("Cleaning data...")

    df = df_raw.copy()
    df.columns = df.columns.str.lower().str.strip()

    df.rename(columns={
        "financial_year": "financial_year",
        "cpi_c_inflation_": "cpi_c_inflation"
    }, inplace=True)

    df["cpi_c_inflation"] = pd.to_numeric(df["cpi_c_inflation"], errors="coerce")
    df.dropna(inplace=True)

    df["fy_start"] = df["financial_year"].apply(
        lambda x: int(str(x).split("-")[0])
    )

    df.sort_values("fy_start", inplace=True)
    df.reset_index(drop=True, inplace=True)

    print(f"Cleaned dataset rows: {len(df)}")
    return df

def save_clean_csv(df: pd.DataFrame, cfg: Config) -> None:
    cfg.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(cfg.CLEAN_CSV, index=False)
    print(f"Clean data saved → {cfg.CLEAN_CSV}")
