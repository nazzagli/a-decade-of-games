# a-decade-of-games
Collected almost a decade of my App Store history to track the mobile game industry's genre eras and retentions through my own downloads, with a close-up case study of one game.

This is my term project for DSA 210 Introduction to Data Science. We had to use our own data, so I downloaded my history from Apple. I chose to focus on the mobile games in it, mostly hyper-casual ones, because I want to have more insight about  game industry and build a career.

I've downloaded around 290 mobile games since 2018. Most of them I deleted within a few days.

## What I want to find out

- **Did my taste follow the industry?** How the games I downloaded changed over eight years, and whether that matches mobile gaming trends.
- **Rabbit holes:** Does one game's ad lead me to the next game? Do all the games I downloaded in the same day from the same studio?
- **Retention:** How long did I actually keep playing a game after downloading it?
- **When do I play games?:** Do I download more games in busy or stressful periods?

## Planned sections

1. **Download history**: genres, studios and download sprees over eight years
2. **Retention**: how long I kept playing a game after downloading it, using my Game Center data
3. **Case study**: a closer look at one game, Magic Sort. It's not necessarily my most-played game, but it's the one where my progress is recorded in detail: I reached Level 1000 about four months after installing it, and Game Center logged the date of every 100 levels.

## Data

All of it is my own:

- **Apple purchase history**: every app I downloaded or paid for, January 2018 to November 2026 (866 orders, about 900 apps)
- **Game Center**: games played, last-played dates and achievements, from my Mac's local cache

Only the game-related part of the data is in this repo. The raw exports also contain my other apps and account details, so they stay on my computer.

### Limitations

The data is limited. Apple only tells me what I downloaded, when, and how much I paid. It doesn't say how long I played or when I deleted a game. Game Center fills part of that gap, but only for the games that use it. In addition I will request a detailed track of my activites from the game studio. 

## Use of AI

I used Claude to:

- convert the plain text I copied from Apple's purchase history site into a CSV file and format it
- pick out the games from the roughly 900 apps in my history

I'll keep using it later in the project when needed, and I'll note each use here.

---

This is an independent project using my own data. It isn't affiliated with any of the games or companies mentioned.
