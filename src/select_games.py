"""Keep only games from the parsed purchase history.

Game labels were assigned by reading every app name (AI-assisted, then reviewed by hand).
Borderline cases (party/trivia/colouring/fitness apps) are kept but flagged in `needs_review`.
Order IDs are dropped so the output can be published.

Usage: python3 src/select_games.py data/raw/apple_purchases.csv data/processed/games.csv
"""
import csv
import re
import sys

GAMES = """
Unscrew: Screw Pin Jam Puzzle | Catan Universe | Colonist.io - Catan Inspired | Loop Master: Colour Jam Sort
Ürünler Akını! 3D Sıralama | Eşya Düzenleme: Meydan Okuma | Gecko Out | Tidy Puzzle: Perfect Satisfy | Magic Sort!
Math Solitaire: Number Puzzle | Queenzle - Queen Puzzle Game | Zarta - Tricky Trivia Party | Jewel Coloring
Catdom: Color Hole | Jigmerge™ Puzzle | Word Merge: Categories | Knit Out | Hotpot Loop: Food Sort
Cake Sort - Color Puzzle Game | Color Slide - Hexa Puzzle | GeoGuessr | Arrows – Puzzle Escape
Solitaire Associations Journey | Wood Screw: Nuts And Bolts | Vita Mahjong | Total Battle－Strateji Oyunları
Wool Crush™-Escape Traffic Jam | Bus Out | Foodie Sizzle | Color Water Sort Wooden Puzzle | Tasty Travels: Merge Game
Drop Away: Color Puzzle | Wool Craze - Unravel Master | TRT Bil Bakalım | Satranç: Öğren,Oyna & Eğitimci
Pocket Chess | lichess • Online Chess | Brain Test 4: Çılgın Mahalle | Rope Untie | Car Screw Escape | Drop Color Joy
Girl Rescue: Dragon Out! | Dreamy Room - Rüya odası | Room Escape: 50 rooms I | Hidden City | Unsolved Case
Murder in Alps: Hidden Mystery | Eventide 3: Legacy of Legends | Hidden Escape: Gizemli Vakalar | Hexa Sort
Cooking Madness-Kitchen Frenzy | Travel Town - Macera Birleşimi | Birleştirerek Pişir | Crowd Express: Boarding Puzzle
Unsolved: Gizli nesneler | Unsolved: Hidden Mystery Games | Trivia Spin - Bilgi Yarışması | Color Block Jam
Perfect Tidy | Housify Cleaning ASMR | Screw Away: 3D Pin Puzzle | Fill Shikaku | Goods Sorting Eşleştirme Oyunu
Bricks n Balls | Screw Sort 3D: Pin Puzzle Game | Wordster - Kelime Ustası Oyunu | Associations: Bilmece
Words of Wonders: Guru | Zen Word® - Bulmaca Oyunu | Get It Right! | Woodber - Classic Number Game
Colorwood Sort Bulmaca Oyunu | Block Blast! | Business Empire: RichMan | Sayı Toplamları - Bulmacaları
Don't Touch The Spikes | Woodle Screw™ Pin Nuts & Bolts | NumMatch: Number Logic Puzzles | Bus Frenzy - Traffic Jam
Idle Office Tycoon - Zengin ol | Crossword Master: Kelime Oyunu | NYT Games: Wordle & Crossword
Number Match: 2048 Puzzle | Home Packing- Organizer games | Chromatic: Color Puzzles | Triple Match 3D: Perfect Goods
Stuff Sort - Sorting Master | Tap Master™ - Take Blocks Away | Ürün Eşleştirme: 3D Sıralama | Pencil Sort™ - Color Sorting
Everyday Puzzles: Mini Oyunlar | Drop Jelly | Triple Tile | Solitaire Grand Harvest | Township | State.io - Dünyayı Fethet
Fill The Fridge! | Zen Match - Relaxing Puzzle | Wood Nuts & Bolts Puzzle | Photo Roulette | Seçim Oyunu 2 | Hay Day
Chess.com - Play and Learn | Earthle Global Geography Games | 5 Letter - Word search puzzle | Wordle! | Backgammon Plus!
Clash Royale | Count Masters: Crowd Runner 3D | Ocean Fish Evolution | Fishdom | Bil-Geç: Bilgi Yarışması
QuizzLand. Quiz & Trivia game | Seterra Geography | Crossword: Arrowword | Çengel | Wood Block Puzzle Games
Pişti - Online | Gin Rummy: Classic Card Game | Dost Kazığı HD | Solitaire - Sabır Kart Oyunu | 51 HD | Batak Online
BlocksSliderGame | Pub Story - Parti Oyunları | Zombies, Run! | Psych! Outwit Your Friends | Word Collect : Word Search
Gardenscapes | Water Sort Puzzle | Tile Master - Classic Match | Parking Jam 3D | X2 Blocks: Number Block Puzzle
Chess Royale: Play Board Game | Among Us! | 94% | Kolay oyun - Akıl oyunları | BitLife - Life Simulator
Choices: Stories You Play | Episode - Choose Your Story | Güzel Evim - Rüyalarını Planla | Spiral Roll
Plato: Çok Oyunculu Oyunlar | Hoop Stack | Juicy Stack - 3D Tile Puzzlе | Sudoku Daily - Classic Puzzle | Crowd City
Johnny Trigger | Woodturning 3D | Push'em all | Fit the Ball 3D | 101 YüzBir Okey Plus | Blockudoku - Blok Bulmaca
Slide Hoops | Merge Dragons! | Merge Plus 2:Adventure | Idle Fitness Gym Tycoon - Game | Super Brain - Funny Puzzle
Zipline Valley | Domino Smash - Domino Oyunu | Kelime Savaşı - Mynet | Wolvesville: Kurt Adam Online
Sand Balls - Digger Puzzle | Marbleous 3D | Color Fill 3D | Origame | Kafem — Restoran Oyunu | 100 Doors Puzzle Box
Where's My Water? 2 | Klondike Adventures: Çiftlik | Jelly Shift - Obstacle Course | Cut Corn
Let Me Out - Addictive Puzzle | Nonogram.com - Sayı Bulmacası | Woody Block Puzzle Brain Game | HAPPY DOGS
Drag n Merge | ZAFUL - My Fashion Story | Ball Paint - Color Puzzle 3D | CodyCross: Çapraz Bulmaca
Extreme Car Driving Simulator | Kelime Sörfü - Kelime oyunu | Traffic Rider | Pick Me Up™ | Crazy Pull Hero
Happy Glass | Chigiri: Paper Puzzle | Shootout 3D | Fit 3D! | Slidey®: Block Puzzle | Line Color 3D | Endless Balls 3D
Fold it! | Endless Balls! | Gentle Sniper | Polysphere: Resim Oyunu | Tank Stars – Savaş Oyunu
Final Fantasy XV: A New Empire | Clean Road | Mr Bullet - Shooting Game | Twist Hit! | Differences - Farkı Bul
House Paint | Bounce Breaker | Slice Hit | Run Race 3D — Parkour oyunu | Color Hole 3D | Folding Blocks | Dig This!
Aquapark.io | Bowmasters - Multiplayer Games | Eğlenceli Yarış: Koş ve kazan! | Words of Wonders: Kelime Oyunu
Magic Tiles 3™ - Piyano Oyunu | AMAZE!!! | Stack Ball 3D | Rush | Smash Hit | Color Switch | Break Bricks - physics balls
What's Your Story?™ | Operate Now: Hospital | Criminal Case: Gizli Nesneler | TENKYU | Paper.io 2
Cooking Craze: Restaurant Game | Ultra Sharp | Dilimler: bulmaca oyunu | Sniper 3D: Silah Atış Oyunları | PLANK!
Tomb of the Mask: Labirent | Süper balçık Eğlence | DIY Slime Maker! Squishy Putty | Super Slime Simulator
Homescapes: Cafe Makeover | Minion Rush: Koşu oyunu | Lep's World - Atlama Oyunu | Super Mario Run | PAC-MAN
Hello Stars | Fly Balloon! | Sudoku.com - Mantık oyunu | Kelimelik | Puzzledom | SPILLZ | Looper! | Tuğla Kırıcı atış
Pipeline Water Connect | Infinite Golf | Ball Smasher ™ | Color by Number：Coloring Games | Colorfy: Boyama Kitabı
UNICORN 3D: Boyama Oyunları | UNICORN: Resim boyama oyunları | Fortnite - Name Changed Due to Legal Dispute
Kebap World - Yemek Oyunu | Bounce Forever! | Hole.io - Original Hole Game | Elbisem Benim | Color Road!
Block Puzzle Wood | Impossible Bottle Flip | Bike Race - Motor Yarış | Weave the Line | Love Balls | Word Hunt ·
Dancing Ball™ | Buddy Flip | Helix Jump | Will it Crush? Idle Crusher | PUBG MOBILE | TSM | Critical Ops: Online PvP FPS
Chef Town | Brain on Line Physics Puzzle | Rider – Stunt Bike Racing | Cookbook Master: Cooking Games | Kilidi Aç
Flip Master | Kick the Buddy: Aksiyon Oyunu | Tahmin Et: Kelime Oyunu | eTABU – Sosyal Oyun
Nebuu - Kelime Tahmin Oyunu | Finger Driver | Koş Sosis Koş! | Dumb Ways to Die 2: The Games | Dumb Ways to Die
Pixel - Sayılarla Boyama | Dumb Ways To Die 3: World Tour | Temple Run | Subway Surfers | Tangle Master 3D
"""

# Kept as games, but worth a second look: party/trivia, colouring, fitness and social-quiz apps.
NEEDS_REVIEW = """
Zarta - Tricky Trivia Party | Jewel Coloring | TRT Bil Bakalım | Trivia Spin - Bilgi Yarışması | Photo Roulette
Bil-Geç: Bilgi Yarışması | QuizzLand. Quiz & Trivia game | Seterra Geography | Pub Story - Parti Oyunları
Zombies, Run! | Psych! Outwit Your Friends | Plato: Çok Oyunculu Oyunlar | Color by Number：Coloring Games
Colorfy: Boyama Kitabı | UNICORN 3D: Boyama Oyunları | UNICORN: Resim boyama oyunları | Pixel - Sayılarla Boyama
Housify Cleaning ASMR | Super Slime Simulator | DIY Slime Maker! Squishy Putty | Süper balçık Eğlence
eTABU – Sosyal Oyun | Nebuu - Kelime Tahmin Oyunu | Tahmin Et: Kelime Oyunu
"""


def norm(s):
    return re.sub(r'\s+', ' ', s).strip().casefold()


def name_set(block):
    return {norm(n) for line in block.strip().splitlines() for n in line.split(' | ')}


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    games, review = name_set(GAMES), name_set(NEEDS_REVIEW)
    rows = list(csv.DictReader(open(src, encoding='utf-8-sig')))

    kept, matched = [], set()
    for r in rows:
        item, app = norm(r['item']), norm(r['seller_or_app'])
        if item in games:            # the game itself was downloaded
            game, publisher, kind = r['item'], r['seller_or_app'], 'download'
            matched.add(item)
        elif app in games:           # something bought or unlocked inside a game
            game, publisher, kind = r['seller_or_app'], '', 'in_app'
            matched.add(app)
        else:
            continue
        kept.append({
            'date': r['date'],
            'game': game,
            'publisher': publisher,
            'kind': kind,
            'item': r['item'] if kind == 'in_app' else '',
            'price_try': r['price_try'],
            'needs_review': norm(game) in review,
        })

    with open(out, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=list(kept[0]))
        w.writeheader()
        w.writerows(kept)

    print(f'{len(kept)} game rows ({sum(k["kind"] == "download" for k in kept)} downloads) -> {out}')
    missing = games - matched
    if missing:
        print('labelled but not found in data:', sorted(missing))
