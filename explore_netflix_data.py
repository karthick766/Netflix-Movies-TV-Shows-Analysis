"""Explore the Netflix catalogue CSV referenced by the supplied Tableau workbook.

Usage:
    python Analysis/explore_netflix_data.py Dataset/netflix_titles.csv
"""
from pathlib import Path
import sys
import pandas as pd

EXPECTED = [
    "show_id", "type", "title", "director", "cast", "country",
    "date_added", "release_year", "rating", "duration",
    "listed_in", "description"
]

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python Analysis/explore_netflix_data.py <path-to-csv>")
    path = Path(sys.argv[1])
    if not path.exists():
        raise SystemExit(f"CSV not found: {path}")

    df = pd.read_csv(path)
    missing_columns = [c for c in EXPECTED if c not in df.columns]
    if missing_columns:
        raise SystemExit("The file is not compatible with the workbook fields. Missing: "
                         + ", ".join(missing_columns))

    print("\\nDATASET OVERVIEW")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print("\\nMISSING VALUES")
    print(df[EXPECTED].isna().sum().sort_values(ascending=False).to_string())

    print("\\nCONTENT TYPE COUNTS")
    print(df["type"].value_counts(dropna=False).to_string())

    for col, label in [
        ("country", "COUNTRY VALUES (raw field; multi-country cells are not split)"),
        ("rating", "CONTENT RATINGS"),
        ("release_year", "RELEASE YEARS"),
    ]:
        print(f"\\n{label}")
        print(df[col].value_counts(dropna=False).head(15).to_string())

    # listed_in can contain several genres in one cell. Split for a simple
    # genre frequency overview, while noting that this counts genre mentions.
    genres = (df["listed_in"].dropna().astype(str)
              .str.split(",").explode().str.strip())
    print("\\nTOP 15 GENRE MENTIONS")
    print(genres.value_counts().head(15).to_string())

    print("\\nDATE ADDED")
    dates = pd.to_datetime(df["date_added"], errors="coerce")
    print(f"Rows with a parsed date_added value: {dates.notna().sum():,}")
    print("Titles added by year:")
    print(dates.dt.year.value_counts().sort_index().tail(20).to_string())

    print("\\nDURATION VALUES (top 15 raw values)")
    print(df["duration"].value_counts(dropna=False).head(15).to_string())

if __name__ == "__main__":
    main()
