"""The keys for the left hand, and the old ones that still work."""
import pygame
import pytest
from helpers import make_app

from fields import ONE, PEOPLE
from team import LIVE

ORIGINAL, NEWER = "The original game", "Match"


def start(tmp_path, line, two=False):
    app = make_app(tmp_path)
    app.welcoming = False
    if two:
        app.chosen[PEOPLE] = next(value for value in app.options[PEOPLE][0]
                                  if value != ONE)
    app.start_play(line, 5)
    app.pending.clear()
    app.now.notes.clear()
    return app


def said(app, key):
    app.key(getattr(pygame, f"K_{key}"))
    return app.spoken[-1]


@pytest.mark.parametrize("key", ["t", "p"])
@pytest.mark.parametrize("line", [ORIGINAL, NEWER])
def test_t_passes_and_so_does_p(tmp_path, monkeypatch, line, key):
    app = start(tmp_path, line, two=True)       # so you have the ball
    assert app.now.mine
    thrown = []
    app.now.game.state = LIVE
    monkeypatch.setattr(app.now.game, "throw", lambda *_: thrown.append(1))
    said(app, key)
    assert thrown == [1]


def test_questions_of_the_original(tmp_path):
    app = start(tmp_path, ORIGINAL)
    app.now.game.state = LIVE
    assert said(app, "w") == said(app, "l") == app.now.my_text()
    assert said(app, "c") == app.now.time_text()


def test_questions_of_the_new_games(tmp_path):
    app = start(tmp_path, NEWER)
    assert said(app, "w") == said(app, "l") == app.now.my_text()
    assert said(app, "s") == said(app, "v") == app.now.time_and_score()


def test_with_two_players_w_and_s_run(tmp_path):
    app = start(tmp_path, NEWER, two=True)
    count = len(app.spoken)
    for key in "ws":
        app.key(getattr(pygame, f"K_{key}"))
        app.key_up(getattr(pygame, f"K_{key}"))
    assert len(app.spoken) == count
    assert said(app, "l") == app.now.my_text()
    assert said(app, "v") == app.now.time_and_score()


def test_v_changes_the_kick_and_so_does_h(tmp_path):
    app = start(tmp_path, ORIGINAL, two=True)
    before = app.now.game.high
    said(app, "v")
    assert app.now.game.high != before
    said(app, "h")
    assert app.now.game.high == before
