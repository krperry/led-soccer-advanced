# LED Soccer Advanced

Soccer with a team-mate. The original game plays like Mattel's Soccer 2 of
1979: a field of nine sections, passes, low and high kicks, throw-ins, goal
kicks, corner kicks and a goalkeeper, in a rookie and a pro game. Blind and
sighted players play the same game by the same rules, and you can play it
entirely by ear.

In the extended games you see the whole field. Two or three team-mates run
ahead, and you aim your shots and choose how hard they are.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-soccer-advanced/releases/latest) and
run it. You do not need Python or an administrator password. The installer is
not signed, so Windows may warn about it. If there is no release yet, run it
from the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none. Stereo headphones are best, but one ear or
one speaker is enough.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like Mattel's Soccer 2 of 1979. The field has nine sections. The
lights show one of them, with seven columns and five rows. When you run off
its end, the next one comes. Visitor attacks to the right, and Home to the
left.

You have one team-mate, and five defenders are against you. The goal is in
section 1, where a goalkeeper waits in the middle row. Two short beeps tell
you that you are there.

P starts the game with a pass. One press of an arrow is one step. Press two
arrows together for a diagonal step, or use Home, End, Page Up and Page Down.

P passes to your team-mate, straight or diagonally. Then the arrows move the
one who gets the ball. While a low ball rolls, nobody else moves.

Space shoots, in section 1. The ball must cross the goal line in the middle
row, on the ground. You can shoot from anywhere in the middle row, or
diagonally through its last light. Your step has a second, high note at such a
place. Two quick bells mean that nobody is in the way.

The goalkeeper follows the ball up and down. Lure him away from the middle,
then shoot. Don't carry the ball over the goal line: it must be kicked.

In the rookie game a defender who touches the ball only sends it back to you,
or now and then takes it. In the pro game he kicks it away, and it lies free.
Pro kicks have a length by chance, and you can shoot from anywhere.

H changes between a low and a high kick. A high one flies over everybody
between its first and last light, but may go over the goal. In the pro game
Tab lets the arrows move your team-mate instead of you.

A ball over the side line is a throw-in for the other side, and one over the
goal line a goal kick. There are two halves of 45 minutes, and each minute
takes ten seconds. At speed 2 the defenders move twice as fast.

For blind players: the defenders buzz one after the other from left to right.
A higher buzz is nearer the top than you. The slow wobble is the goalkeeper. A
bell is your team-mate, and when a second note rings with it, a low pass will
get there.

| Key | What it does |
|---|---|
| Arrows | One step; two together for a diagonal |
| Home, End, Page Up and Page Down | One diagonal step |
| P | Pass |
| Space or Enter | Shoot, or start with a pass |
| H | A high or a low kick |
| Tab | Move your team-mate, or yourself again (pro) |
| S | Score |
| T | Time |
| D | Where the defenders and the goalkeeper are |
| L | Where you are, and the section |
| B | Where your team-mate is |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Players:** 1, against the computer; 2, taking turns. At first 1.
- **Skill:** rookie; pro. At first rookie. These are the two games of the
  original.
- **Speed:** 1 or 2. At first 1. At 2 the defenders move twice as fast.
- **Half:** 45, 20 or 10 minutes of the clock. At first 45, which is seven and
  a half real minutes, as in the original.

### The extended games

- **Match:** two halves, and extra time after a tie
- **First to 3 goals:** no clock
- **Penalties:** five kicks for each side

Options:

- **Players:** 1, against the computer; 2, taking turns. At first 1.
- **Computer players:** easy; regular; hard. At first regular.
- **Team-mates:** 2 or 3. At first 2.
- **Offside:** off or on. At first off.
- **Match half:** 1, 2 or 3 real minutes. At first 1.
- **Practice:** Passing triangles, Shooting practice and Goalkeeper practice.

## How to play the extended games

In these games the field has 13 columns and 9 rows, and you play with two or
three team-mates. Hold the arrows to run. Home attacks to the right, and
Visitor to the left.

Your team-mates run ahead to free places. A bell tells where the first one is,
and two short notes the second one. The height is the row, and the side is
left or right of you. When a high note rings with it, the pass is open. Tab
changes the team-mate, and P passes. Then you are the one who has the ball.

To shoot, hold Space. Notes rise: the shot gets harder. Let go at a note with
a bell in it. Too soon is too weak, and the last two lights go over the goal.
While you hold it, Up and Down Arrow aim at the low, middle or high part of
the goal.

The goalkeeper is a slow wobble. Its height is his row. He stays in front of
the ball, so aim at another part. He needs a moment before he moves, and hard
shots are fast.

A buzz is a defender: high when above you, low when below. Two quick buzzes
are right beside you. When you hear three rising chirps, the ball is about to
be stolen: step away or pass. A defender on the way of a shot blocks it.

When the computer has the ball you are the defender nearest to it. The ball
sounds from its side, and bends up or down to its row. Twice means that you
are beside it: press Space to reach for it. Tab takes another defender.

In penalties the goalkeeper is you when the computer shoots. After the kick
you hear a note for the low, middle or high part. Go there with Up or Down
Arrow.

The match has two halves, and extra time after a tie, where one goal wins. In
First to 3 goals there is no clock. In Penalties each side has five kicks. The
practice has passes in triangles, shots, and goalkeeping.

The option Offside adds a rule: you may not pass to a team-mate in the other
half who is nearer the goal than you and all the defenders.

Two players: the one with the ball has the arrows, Space and P. The other one
defends with W, A, S and D, reaches with F, and takes another defender with Q.

| Key | What it does |
|---|---|
| Arrows | Run. Hold them, and two together for a diagonal. |
| Space or Enter | Start. Hold it for a shot, and let go. On defense: reach for the ball. |
| Up and Down Arrow, while you hold Space | Aim |
| P | Pass |
| Tab | The other team-mate. On defense: another defender. |
| W, A, S and D | Run on defense, for two players |
| F and Q | Reach for the ball, and another defender, for two players |
| S | Score |
| T | Score and time |
| D | Where the defenders are |
| L | Where you and the ball are |
| B | Where your team-mates are, and who is open |
| G | The goal, the goalkeeper and your aim |

## Practice

Practice is in Options, when Game type is extended.

- **Passing triangles:** pass until one is stolen, at most 20 times
- **Shooting practice:** ten shots past the goalkeeper
- **Goalkeeper practice:** ten shots to save

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | One step; two together for a diagonal. |
| Left stick, across a corner | The same, one step across the corner. |
| A | Shoot, or start with a pass. |
| B | Pass. |
| X | A high or a low kick. |
| Y | Where the defenders and the goalkeeper are. |
| Left bumper | Where your team-mate is. |
| Right bumper | Where you are, and the section. |
| Left trigger | Score. |
| Right trigger | Move your team-mate, or yourself again (pro). |
| Right stick, up and down | Choose one of these, and press the stick to do it: Time. |

### The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Run. Hold them, and two together for a diagonal. |
| Directional pad or left stick, up and down, while you hold A | Aim. |
| Left stick | It goes in eight directions. |
| A | Start. Hold it for a shot, and let go. On defense: reach for the ball. |
| B | Pass. |
| X | The other team-mate. On defense: another defender. |
| Y | Where the defenders are. |
| Left bumper | Where your team-mates are, and who is open. |
| Right bumper | Where you and the ball are. |
| Left trigger | The goal, the goalkeeper and your aim. |
| Right trigger | Score and time. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Score. |
| Second controller | With two people and two controllers, each has one side. The side that defends runs with the left stick or the directional pad. A reaches for the ball, and X changes the defender. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in this folder:

    %APPDATA%\LED Soccer Advanced

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game, and three
ticks count you in when you go on.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDSoccerAdvancedSetup-<version>.exe` with Inno Setup 6. If Inno
Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the original: nine sections, kicks, restarts and the
  goalkeeper
- `game.py`: the new games: aimed shots, offside, halves and penalties
- `handheld.py`: keys, words and sounds of the original
- `team.py`: team-mates, passes, steals and computer players of the new games
- `teamplay.py`: keys, words and sounds that go with team.py
- `plays.py`: what is special about soccer there
- `fieldsounds.py`: sounds that games with teams share
- `fields.py`: held arrows, sides and the round of guiding sounds
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Soccer Advanced is open source under the [MIT License](LICENSE). It is by
Ken Perry and builds on [LED
Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
