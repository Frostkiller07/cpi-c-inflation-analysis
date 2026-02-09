import time
import requests
import pandas as pd
from .config import Config


def fetch_all_records(cfg: Config, limit: int = 6) -> pd.DataFrame:
    api_key = cfg.api_key()
    offset = 0
    all_records = []

    print("Fetching data from API...")

    # Use a session + browser-like headers
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
        "Accept": "application/json,text/plain,*/*",
        "Accept-Language": "en-US,en;q=0.9",
        "Connection": "keep-alive",
    })

    while True:
        params = {
            "api-key": api_key,
            "format": "json",
            "limit": limit,
            "offset": offset
        }

        # Simple retry loop (handles 10054 + transient drops)
        last_error = None
        for attempt in range(1, 6):
            try:
                response = session.get(cfg.BASE_URL, params=params, timeout=60)
                response.raise_for_status()
                data = response.json()
                break
            except requests.exceptions.RequestException as e:
                last_error = e
                if attempt == 5:
                    raise
                wait = 2 ** attempt  # 2, 4, 8, 16...
                print(f"Request failed (attempt {attempt}/5): {e}")
                print(f"Retrying in {wait}s...")
                time.sleep(wait)

        records = data.get("records", [])
        if not records:
            break

        all_records.extend(records)
        offset += limit

        # Since total=6, this prevents extra calls if you used limit=6
        if len(records) < limit:
            break

    print(f"Fetched {len(all_records)} records.")
    return pd.DataFrame(all_records)


def save_raw_csv(df: pd.DataFrame, cfg: Config) -> None:
    cfg.RAW_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(cfg.RAW_CSV, index=False)
    print(f"Raw data saved → {cfg.RAW_CSV}")
