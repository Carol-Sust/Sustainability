"""Shared helpers for the climate-targets-tracker notebooks."""
from pathlib import Path
import re
import unicodedata

import duckdb
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
INTERIM = ROOT / "data" / "interim"
PROCESSED = ROOT / "data" / "processed"
REFERENCE = ROOT / "data" / "reference"
DB_PATH = PROCESSED / "climate_targets.duckdb"


def load_config() -> dict:
    with open(ROOT / "config.yaml") as f:
        return yaml.safe_load(f)


def connect(read_only: bool = False) -> duckdb.DuckDBPyConnection:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    return duckdb.connect(str(DB_PATH), read_only=read_only)


def save_table(con, name: str, df: pd.DataFrame) -> None:
    """Replace a DuckDB table with the contents of a DataFrame."""
    con.register("_tmp_df", df)
    con.execute(f"CREATE OR REPLACE TABLE {name} AS SELECT * FROM _tmp_df")
    con.unregister("_tmp_df")
    print(f"{name}: {len(df)} rows saved")


def pick_col(df: pd.DataFrame, candidates: list, required: bool = True):
    """Return the first column whose name matches one of the candidates (case-insensitive)."""
    lookup = {str(c).lower().strip(): c for c in df.columns}
    for cand in candidates:
        if cand.lower() in lookup:
            return lookup[cand.lower()]
    if required:
        raise KeyError(f"None of {candidates} found. Columns are: {list(df.columns)}")
    return None


def standardize(df: pd.DataFrame, spec: dict, optional: tuple = ()) -> pd.DataFrame:
    """Rename columns to our own names using a {our_name: [candidates]} spec."""
    out = pd.DataFrame(index=df.index)
    for name, candidates in spec.items():
        col = pick_col(df, candidates, required=name not in optional)
        out[name] = df[col] if col is not None else pd.NA
    return out


def latest_file(folder: Path, pattern: str) -> Path:
    """The newest file matching a pattern, assuming the date is in the name (YYYY-MM-DD)."""
    files = sorted(folder.glob(pattern))
    if not files:
        raise FileNotFoundError(f"No file matching {pattern} in {folder}")
    return files[-1]


def date_from_name(path: Path) -> pd.Timestamp:
    match = re.search(r"\d{4}-\d{2}-\d{2}", path.name)
    if not match:
        raise ValueError(f"No YYYY-MM-DD date in file name: {path.name}")
    return pd.Timestamp(match.group())


LEGAL_SUFFIXES = (
    r"\b(sa|ag|plc|inc|nv|se|spa|ltd|limited|corp|corporation|co|company|group|"
    r"holding|holdings|gmbh|oyj|ab|asa|as|sanv|bv|kgaa|llc|lp)\b"
)


def normalize_name(name) -> str:
    """Lowercase, no accents, no punctuation, no legal suffixes: 'Nestlé S.A.' -> 'nestle'."""
    if pd.isna(name):
        return ""
    text = unicodedata.normalize("NFKD", str(name)).encode("ascii", "ignore").decode()
    text = text.lower().replace("&", " and ")
    text = re.sub(r"[.,']", "", text)
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(LEGAL_SUFFIXES, " ", text)
    return re.sub(r"\s+", " ", text).strip()