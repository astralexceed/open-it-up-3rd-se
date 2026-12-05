# Open It UP: The 3rd SE Reimplementation

An open-source reimplementation of the **Pump It Up: The O.B.G. Season Evolution** (SE, R4 v3.25, August 2000) engine, made to play the game on modern platforms without the original arcade hardware. It follows Open It UP: 1st, 2nd and 3rd Reimplementation and is built on the same engine, read again from the SE's own binary.

> **In development.** The whole machine runs: attract loop and demo, title, mode choice, each mode's song list, the game, results, the bonus stage, the ending and the service menu. There is very little footage of the original to compare with, so expect small differences.

> This repository contains no game files. You need your own copy to play.

> **Web version:** it only works from a web server. Double-clicking `piu.html` will not load the game. See [Web version](#web-version).

## About

Open It UP replicates the behavior of the original binary: game rules, timing, scoring, the life bar, screens, the service menu and game modes. The goal is to behave like the machine, not to reinterpret it. That is why the game runs at a fixed 60 frames per second, at any resolution you want.

- **Open source.** All the code in this repository is under the [MIT](LICENSE) license. Anyone can study it, fix it or port it.
- **BYOG: bring your own game.** The engine includes no images, music, charts or code from the original game. The launcher reads a backup of your own copy and extracts the files once, on your own computer. Nothing is uploaded anywhere.
- **100% AI-assisted.** This project was made entirely with the help of artificial intelligence. We aim to make the game available and preserve it, not to produce handcrafted work. Fixes are welcome.
- **Preservation.** We support the preservation and rescue of abandonware. Arcade games depend on hardware that ages and disappears, and this is an attempt to keep this one playable.

### What the SE brings

- **Six modes:** Easy, Hard, Double, Remix, Battle and the secret **Crazy**, plus a Remix Double list (see [Game modes](#game-modes)).
- **A song list per mode**, two songs at a time, with a preview of each song.
- **The first bonus stage** of the series, and a special **ending** for flawless play.
- **Stricter timing** than the O.B.G.
- **MP3 music** on the disc, encrypted. The extractor decrypts it with the key from your own copy of the game; this program does not include it.

## Download and play

Download your version from the **Releases** section of this repository. None of them include game files.

| Version | File | Status |
|---|---|---|
| Windows | `.exe` | New, in testing |
| macOS (Apple Silicon) | `.zip` with the `.app` | New, in testing |
| Web | `.zip` (needs a web server, see [below](#web-version)) | New, in testing |

You will need these files from your own copy:

| File | Purpose | Required? |
|---|---|---|
| The SE's CHD (any file name) | BGAs, steps, sprites, title pictures, the music and the key to read it | Yes |
| `piu10.u9` | Extra sound effects (grades, coins, menus and more), the same file the O.B.G. uses | No, but those effects will be missing |

To make the CHD from a BIN/CUE backup, use `chdman` (part of MAME's tools, for example from `brew install rom-tools`):

```
chdman createcd -i game.cue -o game.chd
```

The SE's disc has three silent audio tracks before the data track; keep them in the CUE, the extractor finds the data track by itself.

**Windows.** Put the `.exe` in its own folder and open it. The program is not signed, so Windows may block it: choose **More info > Run anyway**.

**macOS.** Unzip the file, put the `.app` in its own folder and open it. It is not signed by Apple, so macOS will block it the first time: allow it in **System Settings > Privacy & Security > Open Anyway**.

To modify the game or compile it yourself, see [BUILDING.md](BUILDING.md).

### Web version

The web version **needs a web server**. If you double-click `piu.html`, the browser opens it as a local file and blocks the storage the game needs, so it will not load.

1. Unzip `OpenItUP3rdSE-Web.zip` into its own folder.
2. Open a terminal in that folder and start a local server ([Python](https://www.python.org/downloads/) required; on Windows, use `py` if `python3` is not found):

   ```sh
   python3 -m http.server 8000 --bind 127.0.0.1
   ```

3. Open <http://localhost:8000/piu.html> in a recent browser with WebGL 2 (Chrome, Edge, Firefox or Safari). Keep the terminal open while you play; `Ctrl+C` stops the server.

Any other web server works too. To put it online, upload the contents of the `.zip` to a static host served over **HTTPS**. Never upload the game files: each visitor picks their own copy, and it is extracted in their browser.

### Updating and saved data

Download the new version and replace the program. On Windows and macOS, keep the `Data` folder next to it so you don't have to extract again. On the web, reload the page with `Cmd+Shift+R` or `Ctrl+Shift+R`.

| Version | Extracted files | Settings, controls and the machine's settings |
|---|---|---|
| Web | That site's browsing data | That site's browsing data |
| macOS and Windows | `Data` folder, next to the game | `Data/settings.json` and `Data/eeprom.bin` |

On the web, clearing the site's data means extracting again. If macOS or Windows cannot write next to the program, they use `~/Library/Application Support/Open It UP 3rd SE` or `%LOCALAPPDATA%\Open It UP 3rd SE`. Other versions of Open It UP keep their files apart, so they can live side by side.

## How to play

1. In the launcher, choose the game's CHD (any file name) and, if you have it, `piu10.u9`. You only do this once.
2. Adjust the settings, such as the aspect ratio and screen filter (turn on [AUTO PLAY](#auto-play) if you play without a dance pad), then press **Launch game**. Launching is like turning the machine on: it starts with no credits.
3. Insert coins. By default, 5 coins are 1 credit, and each player pays one credit.
4. Step on the **center** of your pad on the title screen.
5. On the mode screen, step on a corner to choose and on **the same corner again** to confirm, before the countdown ends.
6. On the music screen, the lower corners move the list and the upper corners choose one of the two songs shown; step on it again to play it.
7. Step on each arrow as it reaches the fixed arrows at the top.

With SHOW HELP on, a how-to-play screen comes before the mode screen. While nobody plays, the attract loop shows the logo, the intro, the title and a demo song.

A second player can join on the mode or music screen by stepping on their center panel, if there is a credit (not in Double).

### Controls

These are the default keys.

| Panel | Player 1 | Player 2 |
|---|---|---|
| Up-left ↖ | `Q` | `U` |
| Up-right ↗ | `E` | `O` |
| Center ● | `S` | `K` |
| Down-left ↙ | `Z` | `M` |
| Down-right ↘ | `C` | `.` |

| Action | Key |
|---|---|
| Insert coin | `5` or `6` |
| Service menu: open and move (TEST) | `F2` |
| Service menu: select (SERVICE) | `F3` |
| CLEAR button | `F4` |
| Back to the launcher (turns the machine off) | `Esc` |
| Close the game | `Cmd+Q` on macOS, `Alt+F4` on Windows |

On some Macs the `F` keys need `Fn`. Game keys do not work in the launcher. Outside the service menu, SERVICE also counts as a coin. CLEAR empties the coins, and during a song it leaves the song.

To change them, open **Additional settings > Map controls** in the launcher. Click a panel, coin or service button, press the key you want, and press **Save** when you are done. A key cannot be used for two things. **Reset** restores the defaults, and `Esc` cancels. `Esc` cannot be assigned.

### Audio calibration

If the music feels out of step with the arrows, open **Additional settings > Calibrate audio** in the launcher. Listen to the beat, press any key on each one 20 times, and press **Save**. The arrows then wait for what you actually hear. It does not change the game's rules or timing windows. Calibrate again if you change speakers or headphones. **Set to 0** turns it off.

### Adaptive aspect ratio

**Adaptive (fills the screen)** in **Aspect ratio** stretches the game to the whole window, or the whole screen in fullscreen, whatever its shape: 16:10 like many Macs, 21:9, or a window you resized. **Original (4:3)** keeps the shape of the arcade monitor and **Widescreen (16:9)** stretches it to 16:9. Adaptive is not part of the original game.

### CRT Filter

**Screen filter** lets you play as if on an arcade monitor. **CRT Filter** works with every aspect ratio. **CRT Filter (Bezel)** is only offered with **Widescreen (16:9)**: the game keeps its 4:3 shape inside a 16:9 bezel. Both have soft scanlines on the game's 480 lines, the fine grid of a tube and a little glow around bright things. The game is still drawn at your screen's resolution, so nothing gets blurry. They only change how it looks, not the game, and they are not part of the original game.

The bezel is `Data/crt/bezel.png`, next to the game; it is written there the first time you use **CRT Filter (Bezel)**. To use another one, replace that file with a PNG of any size whose middle is see-through: the game puts the picture in the see-through window, and the frame's shadow falls on its edges. If the file cannot be read, the game goes back to the one it carries. The web version uses `bezel.png` next to `piu.html`.

### AUTO PLAY

To follow the songs without a dance pad, turn on **AUTO PLAY (every arrow PERFECT)** in **Additional settings**. The machine steps every arrow on its exact time and judges it PERFECT; your own steps still light the pads but do not count. It works in every mode, with one or two players.

Songs played with AUTO PLAY count like any other: the score and the grade show them, and they can earn the [bonus stage and the ending](#bonus-stage-and-the-ending). It is saved with the other settings, so remember to turn it off when you want to play for real. It is not part of the original game and does not change the demo.

### Anti screen burn

The original draws the life bar, its low-life warning and the DEMO sign on every other frame, so they flicker 30 times a second (on a CRT they looked half bright). Shown for a long time, that flicker can leave marks on some modern screens. Turn on **Anti screen burn (no flicker)** in **Additional settings** and they stay on screen without flickering, at the brightness the flicker gives to the eye. It only changes how they look, not the game, and it is not part of the original game.

### Life and grades

PERFECT and GREAT raise the life bar and keep the combo; GOOD breaks the combo; BAD and MISS break it and take life, a MISS much more. STAGE BREAK sets from which stage the life bar can run out mid-song and end the game; with the default setting it cannot happen on stage 1.

Each song ends with a rating from your PERFECT, GREAT, GOOD, BAD and MISS, plus your best combo (how it is counted is [below](#bonus-stage-and-the-ending)). **DANCE GRADE** shows your grade over your totals, and the announcer says the better grade of the two players.

| Grade | Rating |
|---|---|
| The best | 1.0 or more, with no MISS |
| Second | 0.9 or more |
| Third | 0.8 or more |
| Fourth | 0.7 or more |
| Fifth | 0.6 or more |
| Failed | below 0.6: the game ends |

## Game modes

| Corner | Mode | Players | Stages |
|---|---|---|---|
| ↖ | Easy | 1 or 2 | 3, and a bonus stage |
| ↗ | Hard | 1 or 2 | 3, and a bonus stage |
| ↙ | Double (1 player) or Battle (2 players) | 1 / 2 | Double 3 and a bonus stage; Battle 3 |
| ↘ | Remix, or Crazy once its code is in | 1 or 2 | Remix 2; Crazy 3 and a bonus stage |

- **Choosing a song.** Each mode has its own list (Easy 26 songs, Hard 32, Double 30, Remix 8, Crazy 22). Two songs show at a time: the lower corners move the list two by two (hold them to keep moving), and an upper corner previews a song; step on it again to play it.
- **Double.** One player uses both pads, with 10 panels.
- **Battle.** Both players dance songs picked at random (four cards). When a combo of 15 or more breaks, the rival gets an effect for a while (speed, VANISH, shuffled arrows or APPEAR). A bar shows who is ahead. Three songs, then the results show who won.
- **Remix.** Long remixes, two stages.
- **Crazy.** The SE's secret mode (see [Cheats](#cheats)): the hard songs with their hardest steps where they have them.

### Bonus stage and the ending

Nothing is kept between games: everything depends on how you play during the same credit. With two players, the better rating counts. This is the first Pump It Up with a bonus stage.

- **Easy, Hard and Crazy.** A rating of 0.9 or more on the three stages.
- **Double.** 1.0 or more on stage 1 (practically perfect), and 0.9 or more on stages 2 and 3.
- Before stages 2, 3 and the bonus the game shows its "try next stage" pictures.
- **The ending.** A game with no GOOD, BAD or MISS at all, since the last game over, shows a special ending with its own music instead of the game over. The player who did not join counts as missing every arrow (as on the original), so it takes two flawless players. The attract mode's demo counts too.

The rating is your PERFECT count plus 0.9 of each GREAT, 0.6 of each GOOD, minus 0.5 of each BAD and 1 of each MISS, plus 0.03 of your best combo, all divided by the number of rows. 0.9 and 0.8 are the second and third best grades.

The SE judges strictly: at 150 BPM a PERFECT is about ±33 ms (on the O.B.G., ±60 ms), a GREAT ±80 ms and a GOOD ±120 ms. Calibrate the audio from the launcher if every step feels early or late.

### Event mode

Turn it on from the service menu: GAME OPTION, set GAME MODE to EVENT, then SAVE AND EXIT.

- Credits are not needed.
- Each game is **one song**, chosen from the mode screen as usual (with two players, Battle is not offered). After the grade, it goes back to the start.
- Nobody fails a song. The score is a grade from 0 to 500, out of every arrow of the song.
- With two players, both get player 1's steps.

### Free play

In COIN OPTION, set COIN SETTING to **FREE**, then SAVE AND EXIT. Nobody needs a credit, and coins are not counted.

## Service menu

Press `F2` at any time to open it.

| Option | Values | Default |
|---|---|---|
| GAME MODE | Normal, Event | Normal |
| LEVEL | 1.Easy, 2.Normal, 3.Hard | 2.Normal |
| STAGE BREAK | Off, 1 to 4 Stage | 2 Stage |
| LANGUAGE | English, Chinese (the texts of the selection) | English |
| DEMO SOUND | Off, On (music in the attract loop) | Off |
| SHOW HELP | Off, On (the how-to-play screen) | Off |
| COIN SETTING (in COIN OPTION) | Free, or 1 to 10 coins per credit | 5 |

**DEFAULT SETTING** puts the game options back to their defaults. Use **SAVE AND EXIT** to save. Settings persist after closing the game. Credits are lost when the machine is turned off, as on the original. The service menu also has I/O TEST, EEPROM TEST, SCREEN TEST and SOUND TEST (every song of the disc and every effect). Its first page counts the checks of the sound board's lock, as the original does; here they always pass.

The original machine also lights the cabinet lamps; that is not reproduced.

## Cheats

Enter them by stepping on the panels on the mode or music screen. The keys shown are the defaults. Each player has their own, and they do not work in Battle. Entering a code again turns it off, and **Clear All** removes them all.

The panels also choose on those screens, so avoid stepping on the same corner twice in a row while you type a code: that confirms.

| Cheat | Sequence | P1 keys | P2 keys | Effect |
|---|---|---|---|---|
| **Crazy** | ● ↙ ● ↘ ● ↙ ● ↘ | `S Z S C S Z S C` | `K M K . K M K .` | On the mode screen, ↘ becomes Crazy. Typed in Remix, the long remixes play their hardest steps. |
| **Remix Double** | ↙ ↖ ↙ ● ↗ ↘ ↗ ● | `Z Q Z S E C E S` | `M U M K O . O K` | In Remix with one player (without Crazy): the list becomes the Double remixes. |
| Vanish | ● ● ↗ ↖ ● ↘ ↙ ● | `S S E Q S C Z S` | `K K O U K . M K` | Arrows disappear before reaching the top. |
| Appear | ↖ ↗ ● ↙ ↘ ● ↖ ↗ | `Q E S Z C S Q E` | `U O K M . K U O` | Arrows appear only near the top. |
| Mirror | ● ● ↙ ● ↗ ↘ ● ↖ | `S S Z S E C S Q` | `K K M K O . K U` | Mirrors the arrows. |
| Random | ● ↙ ● ↘ ● ↗ ● ↖ | `S Z S C S E S Q` | `K M K . K O K U` | Each row's arrows fall on random panels. |
| X2 | ● ● ↖ ● ● ● ↗ ● | `S S Q S S S E S` | `K K U K K K O K` | Doubles the speed. |
| X4 | ● ● ↘ ● ● ↖ ● ● | `S S C S S Q S S` | `K K . K K U K K` | Quadruples the speed. |
| X8 | ● ● ↙ ● ↘ ● ● ● | `S S Z S C S S S` | `K K M K . K K K` | Multiplies the speed by 8. |
| Random speed | ↖ ↗ ↘ ● ↙ ● ↘ ↙ | `Q E C S Z S C Z` | `U O . K M K . M` | The speed changes by itself every few beats. |
| No arrows | ↖ ↗ ● ↖ ↗ ● ↖ ↗ | `Q E S Q E S Q E` | `U O K U O K U O` | The arrows are not drawn, but they still count. |
| Copy | ● ● ↖ ↗ ↖ ↗ ● ● | `S S Q E Q E S S` | `K K U O U O K K` | With two players, P2 gets P1's arrows. |
| Reverse copy | ● ● ↗ ↖ ↗ ↖ ● ● | `S S E Q E Q S S` | `K K O U O U K K` | With two players, P2 gets P1's arrows mirrored. |
| Double mirror | ↙ ↘ ● ↖ ↘ ↙ ● ↗ | `Z C S Q C Z S E` | `M . K U . M K O` | Double only: every arrow also appears on its mirror panel. |
| Clear All | ● ● ● ● ● ● ● ● | `S S S S S S S S` | `K K K K K K K K` | Removes all of that player's cheats. |


## Disclaimer

This is a fan project with no affiliation with Andamiro or the Pump It Up rights holders. Trademarks and game content belong to their respective owners. Only use files obtained from a legal backup of your own copy.

## Thanks

The setup screens use the [Inter](https://github.com/rsms/inter) typeface, under the [SIL Open Font License](assets/fonts/OFL-Inter.txt).

To the whole Pump It Up community: to everyone who has kept the machines alive, documented the game and kept dancing for more than 25 years. This is for you. We hope you enjoy it.
