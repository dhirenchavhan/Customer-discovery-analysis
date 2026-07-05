"""
ParkHive Customer Discovery — Survey Data Analysis
-----------------------------------------------------
Analyzes raw survey response data (data/survey_responses.csv) and reproduces the kind of
insight charts shown in the ParkHive pitch deck's "Customer Discovery" and "Survey Results"
slides: respondent split by city, WhatsApp-service willingness, frustration frequency, etc.

Note: the included CSV is a representative sample (12 rows) reconstructed from the deck's
survey-results table for demonstration purposes. Swap in the full 50+ response dataset to
reproduce the deck's exact percentages.

Run:
    pip install -r requirements.txt
    python analyze.py
Outputs charts to the output/ folder and a text summary to stdout.
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "survey_responses.csv"
OUT_DIR = Path(__file__).parent / "output"
OUT_DIR.mkdir(exist_ok=True)


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    return df


def city_split_chart(df: pd.DataFrame):
    counts = df["city"].value_counts()
    plt.figure(figsize=(5, 5))
    plt.pie(counts.values, labels=counts.index, autopct="%1.0f%%", startangle=90,
            colors=["#6c63c7", "#2ec4a3"])
    plt.title("Respondent split by city")
    plt.savefig(OUT_DIR / "respondent_split.png", bbox_inches="tight")
    plt.close()
    return counts


def whatsapp_willingness_chart(df: pd.DataFrame):
    def bucket(response: str) -> str:
        r = str(response).lower()
        if r.startswith("yes"):
            return "Yes"
        if r.startswith("maybe"):
            return "Maybe"
        return "No"

    buckets = df["whatsapp_service"].apply(bucket).value_counts()
    plt.figure(figsize=(5, 5))
    colors = {"Yes": "#2ec4a3", "Maybe": "#e8a33d", "No": "#9e9e9e"}
    plt.pie(buckets.values, labels=buckets.index, autopct="%1.0f%%", startangle=90,
            colors=[colors[b] for b in buckets.index])
    plt.title("Would you use WhatsApp parking?")
    plt.savefig(OUT_DIR / "whatsapp_willingness.png", bbox_inches="tight")
    plt.close()
    return buckets


def frustration_frequency_chart(df: pd.DataFrame):
    all_frustrations = df["frustrations"].str.split(",").explode().str.strip()
    counts = all_frustrations.value_counts()
    plt.figure(figsize=(8, 4))
    counts.sort_values().plot(kind="barh", color="#6c63c7")
    plt.title("Reported frustrations (frequency across respondents)")
    plt.xlabel("Number of mentions")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "frustration_frequency.png")
    plt.close()
    return counts


def willingness_to_pay_summary(df: pd.DataFrame) -> pd.Series:
    return df["willing_to_pay"].value_counts()


def print_summary(df: pd.DataFrame):
    print(f"Total respondents in sample: {len(df)}\n")
    print("-- City split --")
    print(df["city"].value_counts(), "\n")
    print("-- Role split --")
    print(df["role"].value_counts(), "\n")
    print("-- Willingness to pay --")
    print(willingness_to_pay_summary(df), "\n")
    print("-- Daily/frequent search-time pain (15+ min) --")
    heavy_search = df[df["search_time"].isin(["15-30 min", "30+ min"])]
    pct = len(heavy_search) / len(df) * 100
    print(f"{len(heavy_search)}/{len(df)} respondents ({pct:.0f}%) report 15+ min search times\n")


if __name__ == "__main__":
    df = load_data()
    print_summary(df)
    city_split_chart(df)
    whatsapp_willingness_chart(df)
    frustration_frequency_chart(df)
    print(f"Charts saved to {OUT_DIR}/")
