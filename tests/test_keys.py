"""Random keys in every game. Nothing may break, and time must go on.

This file is the same in all games that have it.
"""
import random

import pygame
import pytest
from helpers import make_app, run_for

import main
from fields import ONE, PEOPLE, TWO

KEYS = [pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP, pygame.K_DOWN,
        pygame.K_SPACE, pygame.K_RETURN, pygame.K_TAB, pygame.K_HOME,
        pygame.K_PAGEUP, pygame.K_END, pygame.K_PAGEDOWN, pygame.K_1,
        pygame.K_2, pygame.K_3, *range(pygame.K_a, pygame.K_z + 1)]


@pytest.mark.parametrize("people", [ONE, TWO])
@pytest.mark.parametrize("line", list(main.App.PLAYS))
def test_random_keys_never_break_a_game(tmp_path, line, people):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option(PEOPLE, people)
    rng = random.Random(line + people)
    app.start_play(line, 5)
    for turn in range(700):
        if app.game is None:             # Enter after the end
            app.start_play(line, turn)
        key = rng.choice(KEYS)
        app.key(key)
        run_for(app, rng.choice((0.02, 0.1, 0.3)), 0.02)
        if rng.random() < 0.8:
            app.key_up(key)
        if turn % 50 == 0:
            app.draw()
    assert app.played and app.spoken
    assert all(text.strip() and "  " not in text and "None" not in text
               for text in app.spoken), app.spoken


@pytest.mark.parametrize("line", list(main.App.PLAYS))
def test_the_words_fit_the_picture(tmp_path, line):
    app = make_app(tmp_path)
    app.start_play(line, 1)
    now = app.now
    for text, size in ((now.HINT, 19), (now.prompt(), 28),
                       (now.score_line(), 24)):
        assert app.panel.font(size, True).size(text)[0] < 1180, text


@pytest.mark.parametrize("line", list(main.App.PLAYS))
def test_every_question_has_an_answer(tmp_path, line):
    app = make_app(tmp_path)
    app.start_play(line, 1)
    for _ in range(3):
        for ask in app.now.questions().values():
            assert ask().strip()
        app.now.try_out()
        app.now.show_events()


def test_the_same_presses_give_the_same_game():
    made = []
    for step in (0.01, 0.07):            # small and large steps of time
        play = next(iter(main.App.PLAYS.values()))[0]
        module = __import__(play.setup.__module__)
        engine = next(v for v in vars(module).values() if isinstance(
            v, type) and v.__module__ == "classic")
        game = engine(robots=(0, 1), seed=4)
        for _ in range(round(140 / step)):
            game.update(step)
        made.append((game.ticks, [e for e in game.events]))
    a, b = made
    shorter = min(len(a[1]), len(b[1]))
    assert shorter > 50 and a[1][:shorter] == b[1][:shorter]
