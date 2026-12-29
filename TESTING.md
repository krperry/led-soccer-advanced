# Testing

## Automatic tests

    uv run pytest

- `tests/test_classic.py`: the original
- `tests/test_game.py`: the new games
- `tests/test_keys.py`: random keys in every game, for one and two players
- `tests/test_shell.py`, `tests/test_menu.py` and
  `tests/test_sound_switches.py`: menus, settings, speech, stopping, high
  scores and missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- All 35 places of the original's lights: from which a shot goes in
- Sections, passes, high and low kicks, and touches in both games
- Throw-ins, goal kicks, corner kicks, turnovers and halves
- Aim, power, the goalkeeper and offside in the new games
- Penalties and extra time
- That the sounds tell the place of every player
- Whole games between two computer players
- The same game from small and large steps of time
- Pretended players who only hear the sounds, and score, or save shots

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] A Monarch or another braille display
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured.
- The installer is not signed.
- Linux and macOS have not been tried.
