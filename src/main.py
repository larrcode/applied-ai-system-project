from tabulate import tabulate
from src.recommender import load_songs, recommend_songs

# Three distinct user profiles for stress-testing the recommender (rubric SF6 / core req 6)
PROFILES = {
    "High-Energy Pop": {"genre": "pop", "mood": "happy", "energy": 0.85},
    "Chill Lofi": {"genre": "lofi", "mood": "chill", "energy": 0.35},
    "Deep Intense Rock": {"genre": "rock", "mood": "intense", "energy": 0.95},
}


def print_recommendations_table(profile_name: str, recommendations) -> None:
    """Prints a formatted table of recommendations with title, score, and reasons."""
    rows = [
        [song["title"], song["artist"], f"{score:.2f}", explanation]
        for song, score, explanation in recommendations
    ]
    print(f"\n=== {profile_name} ===")
    print(
        tabulate(
            rows,
            headers=["Title", "Artist", "Score", "Why it was recommended"],
            tablefmt="github",
        )
    )


def main() -> None:
    songs = load_songs("data/songs.csv")
    print(f"Loaded songs: {len(songs)}")

    for profile_name, user_prefs in PROFILES.items():
        recommendations = recommend_songs(user_prefs, songs, k=5)

        print_recommendations_table(profile_name, recommendations)
        print()


if __name__ == "__main__":
    main()
