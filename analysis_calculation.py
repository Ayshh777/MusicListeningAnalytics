
from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import TypedDict

import pandas as pd
import numpy as np


# =====================================================
# MUSIC LISTENING ANALYTICS - AYSHA SHAIK
# CO-1: Data Model, Cleaning and Calculations
# CO-2: Input, Validation and File Handling
# CO-3: Pandas Data Analysis
# =====================================================


# ---------------- CO-1 START ----------------

class ListeningRecord(TypedDict):
    date: str
    track: str
    artist: str
    genre: str
    duration_seconds: int
    play_count: int


def clean_records(raw_rows: list[dict]) -> list[ListeningRecord]:
    """Clean missing or incorrectly formatted values."""

    cleaned: list[ListeningRecord] = []

    for row in raw_rows:
        try:
            cleaned.append({
                "date": str(row.get("date") or "").strip(),
                "track": str(row.get("track") or "").strip(),
                "artist": str(row.get("artist") or "").strip(),
                "genre": str(row.get("genre") or "").strip(),
                "duration_seconds": int(float(row.get("duration_seconds") or 0)),
                "play_count": int(float(row.get("play_count") or 0)),
            })
        except (ValueError, TypeError):
            continue

    return cleaned


def top_artists(records: list[ListeningRecord], top_n: int = 5):
    totals = Counter()

    for record in records:
        totals[record["artist"]] += record["play_count"]

    return totals.most_common(top_n)


def genre_share(records: list[ListeningRecord]):
    totals = Counter()

    for record in records:
        totals[record["genre"]] += record["play_count"]

    total = sum(totals.values())

    if total == 0:
        return {}

    return {
        genre: round(count / total * 100, 2)
        for genre, count in totals.items()
    }


def total_listening_hours(records: list[ListeningRecord]) -> float:
    total_seconds = sum(
        record["duration_seconds"] * record["play_count"]
        for record in records
    )

    return round(total_seconds / 3600, 2)


def monthly_trend(records: list[ListeningRecord]):
    grouped = defaultdict(list)

    for record in records:
        grouped[record["date"][:7]].append(record)

    result = {}

    for month, items in sorted(grouped.items()):
        plays = sum(item["play_count"] for item in items)

        hours = round(
            sum(
                item["duration_seconds"] * item["play_count"]
                for item in items
            ) / 3600, 2
        )

        result[month] = (plays, hours)

    return result


def load_csv(path: str) -> list[ListeningRecord]:
    with open(path, newline="", encoding="utf-8") as file:
        return clean_records(list(csv.DictReader(file)))


def run_co1():
    print("\n========== CO-1: MUSIC ANALYTICS ==========")

    try:
        records = load_csv("music_history.csv")

    except FileNotFoundError:
        print("CSV file not found: music_history.csv")
        print("Please create the CSV file and add listening records.")
        return

    print("\nTop Artists:")
    print(top_artists(records))

    print("\nGenre Share:")
    print(genre_share(records))

    print("\nTotal Listening Hours:")
    print(total_listening_hours(records))

    print("\nMonthly Listening Trend:")
    print(monthly_trend(records))


# ---------------- CO-1 END ----------------


# ---------------- CO-2 START ----------------

FILE = Path("listening_history.json")

records: list[ListeningRecord] = []


def input_new_record() -> ListeningRecord | None:

    date = input("Enter Date (YYYY-MM-DD): ").strip()
    track = input("Enter Track Name: ").strip()
    artist = input("Enter Artist Name: ").strip()
    genre = input("Enter Genre: ").strip()

    if not date or not track or not artist or not genre:
        print("Error: No field can be left empty!")
        return None

    try:
        duration_seconds = int(input("Enter Duration in Seconds: "))
        play_count = int(input("Enter Play Count: "))

    except ValueError:
        print("Error: Duration and Play Count must be numbers!")
        return None

    if duration_seconds <= 0 or play_count < 0:
        print("Error: Duration must be positive and Play Count cannot be negative!")
        return None

    print(f"Adding: {track} by {artist}")

    return {
        "date": date,
        "track": track,
        "artist": artist,
        "genre": genre,
        "duration_seconds": duration_seconds,
        "play_count": play_count
    }


def add_record():

    record = input_new_record()

    if record:
        records.append(record)
        print("Record added successfully!")


def view_records():

    if not records:
        print("No records available!")
        return

    print("\n----- Listening Records -----")

    for record in records:
        print(
            f"{record['date']} - {record['track']} - "
            f"{record['artist']} | {record['genre']} | "
            f"{record['duration_seconds']} seconds | "
            f"Played {record['play_count']} times"
        )


def search_record():

    name = input("Enter Track Name to Search: ").strip().lower()

    for record in records:
        if record["track"].lower() == name:
            print(
                f"Record Found: {record['track']} "
                f"by {record['artist']}"
            )
            return

    print("Record not found!")


def update_record():

    name = input("Enter Track Name to Update: ").strip().lower()

    for record in records:
        if record["track"].lower() == name:

            try:
                new_count = int(input("Enter New Play Count: "))

                if new_count < 0:
                    print("Play Count cannot be negative!")
                    return

                record["play_count"] = new_count

                print(
                    f"Record updated successfully! "
                    f"New Play Count: {record['play_count']}"
                )

            except ValueError:
                print("Please enter a valid number!")

            return

    print("Record not found!")


def save_to_file():

    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)

    print("Records saved successfully to JSON file!")


def load_from_file():

    if not FILE.exists():
        return

    try:
        with open(FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            records.extend(clean_records(data))
            print(f"{len(records)} records loaded successfully!")

    except (json.JSONDecodeError, OSError):
        print("Unable to read the JSON file!")


def run_co2_menu():

    records.clear()
    load_from_file()

    while True:

        print("\n========== CO-2 MENU ==========")
        print("1. Add Record")
        print("2. View Records")
        print("3. Search Record")
        print("4. Update Record")
        print("5. Save and Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_record()

        elif choice == "2":
            view_records()

        elif choice == "3":
            search_record()

        elif choice == "4":
            update_record()

        elif choice == "5":
            save_to_file()
            print("Exiting CO-2...")
            break

        else:
            print("Invalid choice! Please try again.")


# ---------------- CO-2 END ----------------


# ---------------- CO-3 START ----------------

def load_to_dataframe(path: str = "listening_history.json"):

    df = pd.read_json(path)

    print("\nDataset Shape:", df.shape)

    print("\nMissing Values:")
    print(df.isnull().sum())

    return df


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:

    print("\nDuplicate Records Before Cleaning:")
    print(df.duplicated().sum())

    df = df.drop_duplicates().copy()

    for col in ["duration_seconds", "play_count"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            df[col] = df[col].fillna(df[col].mean())

    for col in ["track", "artist", "genre"]:
        if col in df.columns:
            mode_values = df[col].mode()

            if not mode_values.empty:
                df[col] = df[col].fillna(mode_values.iloc[0])

    return df


def pandas_analysis(df: pd.DataFrame):

    print("\n========== TOP ARTISTS ==========")

    print(
        df.groupby("artist")["play_count"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    print("\n========== GENRE SHARE ==========")

    genre = df.groupby("genre")["play_count"].sum()

    if genre.sum() > 0:
        print((genre / genre.sum() * 100).round(2))
    else:
        print("No listening data available.")

    print("\n========== TOTAL LISTENING HOURS ==========")

    total_seconds = np.sum(
        df["duration_seconds"].to_numpy()
        * df["play_count"].to_numpy()
    )

    print(f"Total Listening Hours: {total_seconds / 3600:.2f}")

    print("\n========== LISTENING TREND BY DATE ==========")

    print(df.groupby("date")["play_count"].sum())


def run_co3():

    print("\n========== CO-3: PANDAS ANALYSIS ==========")

    try:
        df = load_to_dataframe()

    except FileNotFoundError:
        print("JSON file not found: listening_history.json")
        print("Please run CO-2 and save at least one record first.")
        return

    if df.empty:
        print("No records available for analysis!")
        return

    df = clean_dataframe(df)

    pandas_analysis(df)

    print("\nCO-3 Analysis Completed Successfully!")


# ---------------- CO-3 END ----------------


# ---------------- MAIN MENU ----------------

if __name__ == "__main__":

    while True:

        print("\n======================================")
        print("       MUSIC LISTENING ANALYTICS")
        print("======================================")
        print("1. Run CO-1: Data Cleaning and Calculations")
        print("2. Run CO-2: Input and File Handling")
        print("3. Run CO-3: Pandas Analysis")
        print("4. Exit")

        choice = input("\nSelect CO to Execute: ")

        if choice == "1":
            run_co1()

        elif choice == "2":
            run_co2_menu()

        elif choice == "3":
            run_co3()

        elif choice == "4":
            print("Thank you for using Music Listening Analytics!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, 3 or 4.")
