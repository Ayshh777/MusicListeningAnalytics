"""
Music Listening Analytics - CO4 Data Visualization
Charts adapted from the teacher's Student Dashboard example.

Expected columns:
date, track, artist, genre, duration_seconds, play_count

The program can read music_listening.csv or music_listening.json.
If neither file exists, it uses sample records so you can test the charts.
"""

from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

CSV_FILE = "music_listening.csv"
JSON_FILE = "music_listening.json"

SAMPLE_DATA = [
    {"date": "2026-12-01", "track": "Golden Hour", "artist": "JVKE", "genre": "Pop", "duration_seconds": 210, "play_count": 5},
    {"date": "2026-12-02", "track": "Night Changes", "artist": "One Direction", "genre": "Pop", "duration_seconds": 226, "play_count": 3},
    {"date": "2026-12-03", "track": "Perfect", "artist": "Ed Sheeran", "genre": "Romance", "duration_seconds": 263, "play_count": 4},
    {"date": "2026-12-04", "track": "Believer", "artist": "Imagine Dragons", "genre": "Rock", "duration_seconds": 204, "play_count": 6},
    {"date": "2026-12-05", "track": "Levitating", "artist": "Dua Lipa", "genre": "Pop", "duration_seconds": 203, "play_count": 7},
    {"date": "2026-12-06", "track": "Heat Waves", "artist": "Glass Animals", "genre": "Indie", "duration_seconds": 238, "play_count": 2},
    {"date": "2026-12-07", "track": "Calm Down", "artist": "Rema", "genre": "Afrobeats", "duration_seconds": 212, "play_count": 5},
    {"date": "2026-12-08", "track": "Blinding Lights", "artist": "The Weeknd", "genre": "Pop", "duration_seconds": 200, "play_count": 8},
    {"date": "2026-12-09", "track": "Lovely", "artist": "Billie Eilish", "genre": "Indie", "duration_seconds": 200, "play_count": 4},
    {"date": "2026-12-10", "track": "Unstoppable", "artist": "Sia", "genre": "Pop", "duration_seconds": 217, "play_count": 3},
]


def load_music_data():
    """Load records from CSV/JSON; use sample data if files are not available."""
    if Path(CSV_FILE).exists():
        df = pd.read_csv(CSV_FILE)
        print(f"Loaded music records from {CSV_FILE}")
    elif Path(JSON_FILE).exists():
        df = pd.read_json(JSON_FILE)
        print(f"Loaded music records from {JSON_FILE}")
    else:
        print("No music data file found. Loading sample records for chart testing.")
        df = pd.DataFrame(SAMPLE_DATA)

    required = ["date", "track", "artist", "genre", "duration_seconds", "play_count"]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(
            "Your dataset is missing these columns: " + ", ".join(missing)
            + ". Rename your columns or update the column names in load_music_data()."
        )

    df = df[required].copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["duration_seconds"] = pd.to_numeric(df["duration_seconds"], errors="coerce")
    df["play_count"] = pd.to_numeric(df["play_count"], errors="coerce")
    df = df.dropna(subset=["date", "track", "artist", "genre",
                           "duration_seconds", "play_count"])
    df = df[(df["duration_seconds"] >= 0) & (df["play_count"] >= 0)]

    if df.empty:
        raise ValueError("No valid music records are available for visualization.")
    return df


def show_line_chart(df):
    """Line chart: number of plays over time."""
    daily = df.groupby(df["date"].dt.date)["play_count"].sum().reset_index()
    plt.figure(figsize=(9, 5))
    plt.plot(daily["date"], daily["play_count"], marker="o",
             linewidth=2, label="Total Plays")
    plt.title("Music Listening Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Number of Plays")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


def show_bar_chart(df):
    """Bar chart: most-played artists."""
    artist_plays = (df.groupby("artist")["play_count"].sum()
                    .sort_values(ascending=False).head(10))
    plt.figure(figsize=(9, 5))
    bars = plt.bar(artist_plays.index, artist_plays.values,
                   edgecolor="black")
    plt.title("Top 10 Most-Played Artists")
    plt.xlabel("Artist")
    plt.ylabel("Total Plays")
    plt.xticks(rotation=35, ha="right")
    for bar in bars:
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                 f"{bar.get_height():g}", ha="center", va="bottom")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


def show_pie_chart(df):
    """Pie chart: listening share by genre."""
    genre_plays = df.groupby("genre")["play_count"].sum()
    genre_plays = genre_plays[genre_plays > 0]
    if genre_plays.empty:
        print("No positive play-count data available for the pie chart.")
        return
    plt.figure(figsize=(7, 7))
    plt.pie(genre_plays.values, labels=genre_plays.index,
            autopct="%1.1f%%", startangle=90)
    plt.title("Music Listening Distribution by Genre")
    plt.tight_layout()
    plt.show()


def show_histogram(df):
    """Histogram: distribution of track duration."""
    durations = df["duration_seconds"].dropna()
    if durations.empty:
        print("No duration data available.")
        return
    plt.figure(figsize=(8, 5))
    plt.hist(durations, bins=8, edgecolor="black")
    plt.title("Distribution of Song Durations")
    plt.xlabel("Track Duration (seconds)")
    plt.ylabel("Number of Tracks")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


def show_scatter_plot(df):
    """Scatter plot: track duration compared with play count."""
    plt.figure(figsize=(8, 5))
    plt.scatter(df["duration_seconds"], df["play_count"], alpha=0.8)
    plt.title("Track Duration vs Play Count")
    plt.xlabel("Track Duration (seconds)")
    plt.ylabel("Number of Plays")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def show_box_plot(df):
    """Box plot: track duration grouped by genre."""
    genres = df["genre"].value_counts()
    selected_genres = genres[genres >= 1].index
    plot_df = df[df["genre"].isin(selected_genres)]
    plt.figure(figsize=(9, 5))
    sns.boxplot(data=plot_df, x="genre", y="duration_seconds")
    plt.title("Song Duration Distribution by Genre")
    plt.xlabel("Genre")
    plt.ylabel("Track Duration (seconds)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()


def show_seaborn_bar_plot(df):
    """Seaborn bar plot: average plays per track for each genre."""
    genre_average = (df.groupby("genre", as_index=False)["play_count"]
                     .mean().sort_values("play_count", ascending=False))
    plt.figure(figsize=(9, 5))
    sns.barplot(data=genre_average, x="genre", y="play_count",
                hue="genre", legend=False)
    plt.title("Average Plays per Track by Genre")
    plt.xlabel("Music Genre")
    plt.ylabel("Average Play Count")
    plt.xticks(rotation=30, ha="right")
    sns.despine()
    plt.tight_layout()
    plt.show()


def data_visualization_menu(df):
    """CO4 menu containing all seven chart types."""
    while True:
        print("\n========== MUSIC DATA VISUALIZATION (CO4) ==========")
        print("1. Listening Trend - Line Chart")
        print("2. Top Artists - Bar Chart")
        print("3. Genre Distribution - Pie Chart")
        print("4. Song Duration - Histogram")
        print("5. Duration vs Plays - Scatter Plot")
        print("6. Song Duration by Genre - Box Plot")
        print("7. Genre Analysis - Seaborn Bar Plot")
        print("8. Back to Main Menu")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            show_line_chart(df)
        elif choice == "2":
            show_bar_chart(df)
        elif choice == "3":
            show_pie_chart(df)
        elif choice == "4":
            show_histogram(df)
        elif choice == "5":
            show_scatter_plot(df)
        elif choice == "6":
            show_box_plot(df)
        elif choice == "7":
            show_seaborn_bar_plot(df)
        elif choice == "8":
            break
        else:
            print("Invalid choice. Please select 1 to 8.")


def main():
    try:
        music_df = load_music_data()
        while True:
            print("\n========== MUSIC LISTENING ANALYTICS ==========")
            print("1. Data Visualization (CO4)")
            print("2. Display Dataset Summary")
            print("3. Exit")
            choice = input("Enter your choice (1-3): ").strip()

            if choice == "1":
                data_visualization_menu(music_df)
            elif choice == "2":
                print("\nDataset Preview:")
                print(music_df.head())
                print("\nDataset Information:")
                print("Total Records:", len(music_df))
                print("Total Artists:", music_df["artist"].nunique())
                print("Total Genres:", music_df["genre"].nunique())
                print("Total Plays:", music_df["play_count"].sum())
            elif choice == "3":
                print("Thank you for using Music Listening Analytics!")
                break
            else:
                print("Invalid choice. Please select 1 to 3.")
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print("Unable to create visualizations:", error)


if __name__ == "__main__":
    main()
