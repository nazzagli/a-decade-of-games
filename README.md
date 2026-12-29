# A decade of games

This is my term project for DSA 210 Introduction to Data Science. We could only use our own data, so I looked for something that is really mine. I found it on my phone: Apple keeps a record of every app I have ever downloaded, and a big part of mine is games.

It was also a good fit for me. I love mobile games and I want to build a career in the game industry. I wanted to see my own history the way a game company would look at a player: what I download, how long I stay and what makes me come back.

Between 2018 and 2026 I downloaded **291 mobile games**. I looked for patterns in them, ran some tests and built four mini interactive games to show my findings.

<p align="center">
  <a href="https://nazzagli.github.io/a-decade-of-games/"><img src="docs/img/play.gif" width="720" alt="Short clips of the four games: Rabbit holes, Crowd run, Pour the days and Game rain"></a>
</p>

<h3 align="center"><a href="https://nazzagli.github.io/a-decade-of-games/">▶ Play it in your browser</a></h3>

<p align="center">It takes about five minutes. Nothing to install, and it works on a phone too.</p>

## What I found

*Spoilers! Play first if you want to guess the answers yourself.*

<table>
<tr>
<td width="46%"><img src="docs/img/game-rain.png" alt="Game rain: app icons fall over a city and a phone catches them"></td>
<td><b>1. What I play changed with my life</b><br>In 2018 and 2019 I downloaded almost half of all my games. In 2023, the year of my university entrance exam (YKS), I downloaded only 4. After I started university, the games came back.<br><br>The type changed too. I used to download <i>hyper-casual</i> games: very simple games you play with one finger. Now I mostly download <i>sort &amp; jam</i> puzzles, where you sort colours or clear a traffic jam.</td>
</tr>
<tr>
<td><img src="docs/img/rabbit-holes.png" alt="Rabbit holes: matching shapes on a board turn into holes"></td>
<td><b>2. Does one game lead me to the next?</b><br>Many free games show ads for other games. I call it a <i>rabbit hole</i> when I download two or more games from the same studio on the same day, because one may have led me to the other.<br><br>I found 11 rabbit holes on 8 different days. My busiest day was 28 June 2019: I downloaded 12 games, and three of the rabbit holes are on that day.<br><br><b>Are they real?</b> I checked it with a <i>permutation test</i>. I kept the dates, shuffled the studio names 10,000 times and counted the same-day, same-studio pairs each time. My real data has 17 pairs. The shuffles had 2 on average, and none of them reached 17. So games from one studio really do come together.<br><br>But rabbit holes don't explain most of my downloads: on 34 days I downloaded three or more games, and only 7 of those days had a rabbit hole. I also can't see if I really tapped an ad.</td>
</tr>
<tr>
<td><img src="docs/img/crowd-run.png" alt="Crowd run: a blue crowd runs towards gates with game names"></td>
<td><b>3. Machine learning: can a game's name tell if I will keep it?</b><br><i>Retention</i> means how long a player stays with a game. I know the last day I played for 27 of my games. I was still playing 81% of them after 1 day, 67% after 7 days and 56% after 30 days.<br><br>Then I trained a model that reads only the name of a game and guesses if I played it for at least 30 days. It was right for 20 of the 27 games. With random answers it gets about 13 right, so a name does give a small hint.</td>
</tr>
<tr>
<td><img src="docs/img/pour-the-days.png" alt="Pour the days: test tubes filled with days next to a live chart"></td>
<td><b>4. Can a straight line predict when I reach Level 1000?</b><br>I looked at one game closely: Magic Sort, a puzzle where you pour colours between bottles. I chose it because it is the only game where I know which level I was on and when.<br><br>I drew a straight line through my dates up to Level 600 (linear regression). It fitted them almost perfectly and said I would reach Level 1000 on 5 October. I was there on 25 August, 41 days earlier. I got much faster in August, and <b>I finished the last 100 levels in one day</b>. The line could not know that.</td>
</tr>
</table>

I also checked summers and finals weeks, and found no significant difference in how many games I download. The big changes follow long periods of my life: corona, the exam years and university.

## The analysis

| Notebook | Question | Method |
|---|---|---|
| [1. Downloads](notebooks/01_downloads.ipynb) | How many games did I download, and when? | Counts per year and month |
| [2. Rabbit holes](notebooks/02_rabbit_holes.ipynb) | Does one game lead me to the next one from the same studio? | Permutation test |
| [3. Retention](notebooks/03_retention.ipynb) | How long do I keep playing? How soon do I come back for another game? | D1/D7/D30 retention, Mann-Whitney U test |
| [4. Genres and life](notebooks/04_genres_and_life.ipynb) | Did my taste follow the industry or my own life? | Kruskal-Wallis, Mann-Whitney U and permutation tests |
| [5. Magic Sort](notebooks/05_magic_sort.ipynb) | Could I have predicted when I reach Level 1000? | Linear regression, split by time |
| [6. Names and retention](notebooks/06_names_and_retention.ipynb) | Can a name predict if I will keep the game? | TF-IDF, logistic regression, leave-one-out, permutation test |

## Data

All of it is my own:

- **Apple purchase history:** every app I downloaded or paid for since January 2018, about 900 apps. Only the games are used here. Each one has one of 11 genres, and Claude gave these labels.
- **Game Center:** the games I played, the last day I played them and my achievements, from my Mac.

Only the part about games is in this repo, in [`data/processed`](data/processed). The raw files also have my other apps and account details, so they stay on my computer.

## Limitations

- **Downloads are not play time.** Apple tells me what I downloaded and when, but not how long I played it.
- **Retention covers only 27 games**, the ones that use Game Center. Most hyper-casual games don't use it, so my real retention is probably lower.
- **27 games are very few for machine learning**, and the regression has only 5 training points. I read both as hints, not rules.
- **I can't see which ad I tapped.** Two games from one studio on one day only suggest a rabbit hole.
- **It is one person's data.** It says something about me, not about all players.

## Use of AI

I used Claude to:

- turn the text I copied from Apple's purchase history page into a CSV file, and pick out the games from about 900 apps
- label every game with one of the 11 genres
- help me with coding in the notebooks, training the models and explaining the results
- help me design and code the site and the four games

I used Claude mainly for the parts I could not have done on my own, such as programming a website with playable games. The project itself is mine: I found the idea, collected my own data and decided which questions to ask. I also chose what to keep and what to remove, directed the design of each game, tested them and had them revised until they showed my findings the way I wanted.

---

This is an independent project with my own data. It is not affiliated with any of the games or companies mentioned.
