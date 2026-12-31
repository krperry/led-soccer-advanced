# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job |
|---|---|
| `classic.py` | the original: nine sections, kicks, restarts and the goalkeeper |
| `game.py` | the new games: aimed shots, offside, halves and penalties |
| `handheld.py` | keys, words and sounds of the original |
| `team.py` | team-mates, passes, steals and computer players of the new games |
| `teamplay.py` | keys, words and sounds that go with team.py |
| `plays.py` | what is special about soccer there |
| `fieldsounds.py` | sounds that games with teams share |
| `fields.py` | held arrows, sides and the round of guiding sounds |
| `main.py` | the menus, options and high scores |
| `players.py` | one running game, and the app around it |
| `engine.py` | the steady clock under the rules |
| `waves.py`, `sounds.py` | tools for sounds, and this game's sounds |
| `panel.py`, `device.py`, `picture.py` | lights, keys and cases, and this game's pictures |
| `gamemenu.py` | the main menu: games and options by type |
| `shell.py` | menus, speech, settings, sound channels, main loop |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |

`engine.py`, `waves.py`, `panel.py`, `gamemenu.py`, `shell.py`, `players.py`,
`device.py`, `fields.py`, `team.py`, `teamplay.py`, `fieldsounds.py` and
`tests/test_keys.py` are the same in all games that have them. Each game has
its own copy, so each stands alone.

## A running game

`App.PLAYS` maps every menu line that starts a game to a `Play` and its
settings. `App.now` is the one that runs. A `Play` holds the rules in
`self.game`. A key goes from `Shell` to `Play.press()`, which calls the rules.
The rules answer with events, and each `on_<event>` method makes sounds and
words. Events never change the rules.

## The original field

`classic.Soccer` lets every attack go to the right, and counts its sections
from 9 to 1. The Play and the picture turn this round for Home. After a
turnover the places are mirrored and section n becomes 10 minus n.

A kick goes on light by light in `fly_on()`. A low ball stops at everybody,
and all stand still meanwhile. A high one is stopped only at its first and its
last light. `contact()` settles what a touch does: the ball is lost, comes
back in the rookie game, or is kicked away in the pro game.

`open_shot` gives a blind player two bells at the moment when the picture
shows a free way to the goal.

## The new field

`team.Team` has what games with teams share: held arrows, team-mates who look
for a free place, passes that a defender on the way takes, steals after a
warning, and computer players. `game.Pitch` adds the goalkeeper, aimed shots,
offside, halves and penalties. The goalkeeper sees where a shot goes, but
moves only after a moment.

## The guide

`fields.FieldPlay` plays a round of short sounds, one after the other. The
Play lists them in `scene()`, again for each round, so they are never older
than one round. Sounds of the guide have their own channel and volume.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game.

The main loop uses `time.perf_counter` and never catches up by more than a
tenth of a second. The picture is drawn at most 60 times a second, and only
when something has changed.

## Sound and speech

Each kind of sound has its own channel. A new sound takes the place of the old
one there, and nothing is queued. The channels in `App.ALWAYS` are the game
sounds. All others are for blind players. Each of the two has a switch of its
own. Results are spoken after their sounds. Questions are answered at once.

## Stopping

Losing the window, Escape and F1 stop the game. No time passes there, and
three ticks count you in when you go on.

## Settings and high scores

They are two JSON files. Each is written to a new file which then replaces the
old one. Values that make no sense are ignored when they are read.

`assets/help.html` is made from README.md and ACCESSIBILITY.md by
`make_help.py`.
