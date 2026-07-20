# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

**MagicTunes 1.0**

---

## 2. Intended Use  

MagicTunes generates a ranked list of song recommendations based on a user's stated taste profile. With their favorite genre, favorite mood, and preferred energy level. It assumes the user can articulate their preferences directly (rather than inferring them from listening history), and it assumes those three attributes are enough to represent someone's "vibe" for a given moment. This is a classroom exploration project meant to demonstrate how a simple content based or content recommender works, not a production system for real users.
 

---

## 3. How the Model Works  

MagicTunes compares every song in the catalog to what the user says they want, and gives each song points based on how well it matches. A song gets 2 points if its genre matches exactly, and 1 point if its mood matches exactly. It also gets up to 2 points based on how close its energy level is to what the user asked for the closer the match, the more points, with a perfect match earning the full 2 points. All the points get added up into a single score, and the songs with the highest scores are recommended first, along with a plain language reason for each point they earned.


---

## 4. Data  

The catalog contains 20 songs spanning genres including pop, lofi, rock, ambient, jazz, synthwave, indie pop, EDM, hip-hop, acoustic, metal, country, R&B, classical, and folk. Each song has 10 attributes: id, title, artist, genre, mood, energy, tempo, valence, danceability, and acousticness. The original starter file had 10 songs limited to pop, lofi, rock, ambient, jazz, synthwave, and indie pop; 10 more songs were added to broaden genre and mood coverage. Even at 20 songs, the catalog is still tiny compared to a real streaming library, so many genres (like reggae, K-pop, or Latin music) aren't represented at all, and there's usually only 1-2 songs per genre, which limits variety within any single recommendation. 

---

## 5. Strengths  

The system works cleanly for users with a clear, specific taste. Also someone who says "I want pop, happy, high energy" reliably gets pop/happy/high-energy songs at the top, and the reasons given for each score make it apparent why a song was picked. Since, the scoring is transparent (genre match, mood match, energy closeness are all visible), there's no kind of mystery in the results. Also someone reading the output can trace exactly why "Sunrise City" scored 4.94 for the High Energy Pop profile.
  

---

## 6. Limitations and Bias 

The system doesn't consider tempo, valence, danceability, or acousticness for the dict based scoring path.  It only reallt looks at genre, mood, and energy. It can't catch a great song outside the user's stated genre, even if that song objectively fits their taste, because a genre mismatch always costs the full 2 points. With only 1 to 2 songs per genre in the catalog, users with common tastes get very repetitive recommendations, and songs with unusual mood and genre combinations for their catalog slot are effectively invisible unless they happen to score high anyway.  

---

## 7. Evaluation  

Three distinct profiles were tested: High-Energy Pop (genre=pop, mood=happy, energy=0.85), Chill Lofi (genre=lofi, mood=chill, energy=0.35), and Deep Intense Rock (genre=rock, mood=intense, energy=0.95). Each profile's top 5 results were generated and printed in a formatted table with scores and reasons. The recommendations matched intuition in each case. Also, the top song for every profile was always an exact genre + mood match with high energy closeness, and songs that only partially matched (mood-only, or energy-only) consistently scored lower and appeared further down the list.


---

## 8. Future Work  

Incorporating tempo and valence into the scoring, not just genre, mood, and energy would let the system capture more nuance in a song's "vibe." Adding a diversity penalty so the top 5 don't all come from the same artist or genre would make recommendations feel less repetitive. Expanding the catalog well beyond 20 songs, with more even genre coverage, would also make the results more meaningful and less dependent on which 1 to 2 songs happen to exist in a given genre. 

---

## 9. Personal Reflection  

Building this simulation highlighted how recommendation algorithms translate subjective human tastes into numerical metrics like genre weights and energy deltas. It was surprising to see how a simple math formula could drastically change rankings. Lowering genre weights slightly completely shifted the output from strict filtering to discovering adjacent "vibes." This project changed how I view platforms like Spotify and TikTok; rather than reading minds, these apps rely on deliberate mathematical choices and metadata constraints that actively shape what users get to discover.  
