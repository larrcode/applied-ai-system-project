# 🎵 Music Recommender Simulation

## Project Summary

MagicTunes is a content based music recommender that scores every song in a 20 track catalog against a user's stated taste profile (favorite genre, favorite mood, and target energy level). Each song earns points for matching the user's genre and mood exactly, plus additional points based on how close its energy level is to what the user wants. The top-scoring songs are returned as recommendations, each with a plain-language explanation of exactly why it scored the way it did, so instead of a mysterious "you might like this," the user sees precisely which attributes matched.

---

## How The System Works

Real world platforms like Spotify and YouTube mostly rely on collaborative filtering. Since they look at what similar users listened to and have liked, not just the attributes of the songs themselves. This is how they can recommend something in a genre you've never tried, as long as people with tastes similar to your own loved it. My recommender uses content based filtering instead. It only compares a song's own attributes (genre, mood, energy) to what the user explicitly said they like. It has no idea what other users think, so it structurally can't catch a great song in an unstated genre. Also, if the user's profile says `genre: pop` and a jazz song would actually be a perfect fit, my system still gives it a low score because the genre match never triggers.

**Song features:** id, title, artist, genre, mood, energy, tempo_bpm, valence, danceability, acousticness

**UserProfile fields:** favorite_genre, favorite_mood, target_energy, likes_acoustic

**Algorithm Recipe:** +2.0 points for an exact genre match, +1.0 point for an exact mood match, and up to +2.0 points based on how close the song's energy is to the target (a perfect energy match earns the full 2.0, and the points shrink the further apart they are). The top 5 highest scoring songs are returned.

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

```
Loaded songs: 20

=== High-Energy Pop ===
| Title          | Artist        |   Score | Why it was recommended                                          |
|----------------|---------------|---------|-------------------------------------------------------------------|
| Sunrise City   | Neon Echo     |    4.94 | genre match (+2.0); mood match (+1.0); energy closeness (+1.94) |
| Gym Hero       | Max Pulse     |    3.84 | genre match (+2.0); energy closeness (+1.84)                    |
| Rooftop Lights | Indigo Parade |    2.82 | mood match (+1.0); energy closeness (+1.82)                     |
| Sunday Morning | Reba Cole     |    2.20 | mood match (+1.0); energy closeness (+1.2)                      |
| Corner Block   | MC Static     |    1.90 | energy closeness (+1.9)                                         |

=== Chill Lofi ===
| Title               | Artist         |   Score | Why it was recommended                                          |
|---------------------|----------------|---------|-------------------------------------------------------------------|
| Library Rain        | Paper Lanterns |    5.00 | genre match (+2.0); mood match (+1.0); energy closeness (+2.0)  |
| Midnight Coding     | LoRoom         |    4.86 | genre match (+2.0); mood match (+1.0); energy closeness (+1.86) |
| Focus Flow          | LoRoom         |    3.90 | genre match (+2.0); energy closeness (+1.9)                     |
| Spacewalk Thoughts  | Orbit Bloom    |    2.86 | mood match (+1.0); energy closeness (+1.86)                     |
| Coffee Shop Stories | Slow Stereo    |    1.96 | energy closeness (+1.96)                                        |

=== Deep Intense Rock ===
| Title           | Artist     |   Score | Why it was recommended                                          |
|-----------------|------------|---------|-------------------------------------------------------------------|
| Storm Runner    | Voltline   |    4.92 | genre match (+2.0); mood match (+1.0); energy closeness (+1.92) |
| Gym Hero        | Max Pulse  |    2.96 | mood match (+1.0); energy closeness (+1.96)                     |
| Iron Fracture   | Voltline   |    2.96 | mood match (+1.0); energy closeness (+1.96)                     |
| Bass Drop Fever | DJ Kinetic |    2.94 | mood match (+1.0); energy closeness (+1.94)                     |
| Neon Pulse      | DJ Kinetic |    2.00 | energy closeness (+2.0)                                         |
```

---

## Experiments You Tried

To observe how different scoring mechanics affect recommendations, we tested tuning the weighting logic and expanding song attributes:

1 **Changing Genre Weight (2.0 vs 0.5):**
    **With standard weighting (Genre Weight = 2.0):** The top recommendations strictly filtered for exact genre matches, prioritizing genre alignment over mood or energy proximity.
    **With reduced weighting (Genre Weight = 0.5):** Songs from neighboring genres (e.g., Chill Pop or Ambient) with identical mood and near perfect energy scores surpassed non matching mood songs within the requested genre, creating a more diverse recommendation list.

2  **Testing Diverse User Profiles:**
    **High-Energy Pop Profile:** Surfaced upbeat pop tracks (*Sunrise City*, *Gym Hero*), ranking lower-energy tracks further down.
    **Chill Lofi Profile:** Heavily favored relaxed ambient and lofi cuts (*Library Rain*, *Midnight Coding*) with low energy targets.
    **Deep Intense Rock Profile:** Successfully isolated high-energy rock tracks (*Storm Runner*), displaying that the scoring logic scales consistently across distinct user preferences.

---

## Limitations and Risks

 **Small Catalog Size:** Operating on a 20-song dataset limits cross-genre discovery and restricts variety within niche user profiles.
 **Lack of Audio/Lyrical Analysis:** The system relies entirely on hardcoded metadata tags and does not analyze actual audio waveforms, acoustic harmonics, or lyrics.
 **Genre Filter Bubbles:** Strict weighting on explicit genre tags penalizes relevant songs that fit the user's desired mood/energy simply because they are categorized under a different genre.

---

## Reflection

Read and complete `model_card.md`:

Recommendation systems bridge raw catalog metadata and user intent by converting subjective taste into quantifiable scoring metrics. By breaking down songs into numerical attributes (like energy) and discrete categories (like genre and mood), algorithms can rank hundreds of options deterministically. However, this process reveals that even basic mathematical formulas embed design choices—such as deciding whether genre is twice as important as mood.

These choices directly influence fairness and diversity. If a system heavily favors past user choices or relies on strict metadata alignment, it risks trapping users in narrow filter bubbles while obscuring smaller artists or adjacent genres. Building a transparent scoring function demonstrates that automated recommendations are not neutral; they reflect the biases, thresholds, and priorities programmed into their underlying ranking logic.



