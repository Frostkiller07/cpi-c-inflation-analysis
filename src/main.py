from .config import Config
from .fetch_data import fetch_all_records, save_raw_csv
from .clean_data import clean_dataframe, save_clean_csv
from .analysis import run_analysis
from .visualize import generate_plots

def run_pipeline():
    cfg = Config()

    print("\n=== CPI-C Inflation Analysis Pipeline ===\n")

    # Step 1: Fetch
    df_raw = fetch_all_records(cfg)
    save_raw_csv(df_raw, cfg)

    # Step 2: Clean
    df_clean = clean_dataframe(df_raw)
    save_clean_csv(df_clean, cfg)

    # Step 3: Analyze
    df_final, summary = run_analysis(cfg)

    print("\nSummary Statistics:")
    for k, v in summary.items():
        print(f"{k}: {v}")

    # Step 4: Visualize
    generate_plots(df_final, cfg)

    print("\nPipeline completed successfully.")

if __name__ == "__main__":
    run_pipeline()
