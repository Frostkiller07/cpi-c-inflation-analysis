from dataclasses import dataclass
from pathlib import Path
import os
import dotenv
from dotenv import load_dotenv

# Project root is the parent of /src
ROOT_DIR = Path(__file__).resolve().parent.parent

# Load .env from the project root explicitly
load_dotenv(dotenv_path=ROOT_DIR / ".env")

@dataclass(frozen=True)
class Config:
    ROOT_DIR: Path = ROOT_DIR

    RESOURCE_ID: str = "352b3616-9d3d-42e5-80af-7d21a2a53fab"
    BASE_URL: str = f"https://api.data.gov.in/resource/{RESOURCE_ID}"

    API_KEY_ENV: str = "DATA_GOV_API_KEY"

    RAW_DIR: Path = ROOT_DIR / "data" / "raw"
    PROCESSED_DIR: Path = ROOT_DIR / "data" / "processed"
    FIGURES_DIR: Path = ROOT_DIR / "report" / "figures"

    RAW_CSV: Path = RAW_DIR / "inflation_raw.csv"
    CLEAN_CSV: Path = PROCESSED_DIR / "inflation_clean.csv"

    def api_key(self) -> str:
        key = os.getenv(self.API_KEY_ENV, "").strip()
        if not key:
            raise EnvironmentError(
                f"Missing API key. Ensure {self.ROOT_DIR / '.env'} contains "
                f"{self.API_KEY_ENV}=..."
            )
        return key
