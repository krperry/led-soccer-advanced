"""The original: sections, passes, shots, restarts and two games."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from classic import (CORNER, FLY, GOAL_KICK, KICKOFF, LIVE, LOOSE, OVER, PRO,
                     READY, ROOKIE, THROW_IN, TURNOVER, Soccer)

SCORING = {*((x, 2) for x in range(7)), (5, 3), (5, 1), (4, 4), (4, 0)}


def live(section=5, at=(3, 2), mate=(0, 0), defense=(), keeper=None, **how):
    """Play goes on, and nobody else moves."""
    game = Soccer(**how)
    game.section, game.state = section, LIVE
    game.at, game.mate, game.defense = at, mate, list(defense)
    game.keeper = keeper
    game.wait = game.mate_wait = 999
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_visitor_kicks_off_with_a_pass():
    game = Soccer()
    assert (game.team, game.section, game.state) == (1, 5, READY)
    game.step((1, 0))
    assert game.state == READY and "pass first" in kinds(game)
    game.throw()
    assert game.state == FLY
    game.update(0.3)
    assert game.state == LIVE and game.at == (3, 1) and game.mate == (3, 2)


def test_sections_go_by():
    game = live(at=(6, 2))
    game.step((1, 0))
    assert (game.section, game.at) == (4, (0, 2))
    game.step((-1, 0))
    assert (game.section, game.at) == (5, (6, 2))
    game = live(2, at=(6, 4))
    game.step((1, 0))
    assert game.section == 1 and game.keeper == (6, 2)


@pytest.mark.parametrize("place", [(x, y) for x in range(7)
                                   for y in range(5)])
def test_the_places_to_score_from(place):
    game = live(1, at=place)
    assert game.shot_place == (place in SCORING)
    game.shoot()
    game.update(2)
    assert game.scores[1] == (place in SCORING)


def test_a_rookie_shoots_only_in_section_1():
    game = live(3)
    game.shoot()
    assert game.state == LIVE and "no shot" in kinds(game)
    game = live(3, game=PRO)
    game.shoot()
    assert game.state == FLY


def test_carrying_the_ball_over_the_line_is_a_goal_kick():
    game = live(1, at=(6, 4))
    game.step((1, 0))
    assert (game.team, game.kind, game.section) == (0, GOAL_KICK, 9)
    assert game.scores == [0, 0]


def test_a_ball_over_the_side_is_a_throw_in():
    game = live(4, at=(5, 3), mate=(5, 4))
    game.mate = 5, 4
    game.launch((0, 1), True)
    game.mate = 0, 0                     # nobody is there
    game.update(1)
    assert (game.team, game.kind, game.section) == (0, THROW_IN, 6)
    assert game.at[1] == 4


def test_behind_your_own_line_is_a_corner_kick():
    game = live(9, at=(2, 0), mate=(0, 0))
    game.throw()
    game.mate = 6, 4
    game.update(2)
    assert (game.team, game.kind, game.section) == (0, CORNER, 1)


@pytest.mark.parametrize("touch, team", [(0.01, 0), (0.9, 1)])
def test_a_touch_in_the_rookie_game(touch, team):
    game = live(at=(3, 2), defense=[(5, 2), (0, 4), (1, 4), (2, 4), (3, 4)],
                mate=(6, 2))
    game.rng.random = lambda: touch
    assert not game.open_pass
    game.throw()
    game.update(1)
    assert game.team == team
    if team == 0:
        assert game.kind == TURNOVER and game.section == 5
        assert game.at == (1, 2) and len(set(game.defense)) == 5
    else:
        assert game.state == LIVE and game.at == (3, 2)


def test_a_touch_in_the_pro_game_kicks_the_ball_away():
    game = live(at=(3, 1), defense=[(4, 1)], game=PRO)
    game.rng.random = lambda: 0.9
    game.step((1, 0))
    assert "kicked away" in kinds(game)
    assert game.state in (LOOSE, LIVE) or game.kind == THROW_IN


def test_a_high_kick_flies_over_everybody():
    game = live(at=(0, 2), defense=[(2, 2), (3, 2)], mate=(6, 2), game=PRO)
    game.change_kick()
    game.throw()
    game.update(2)
    assert game.state == LIVE and game.at == (6, 2)
    assert not game.high                 # it is low again


def test_nobody_moves_while_a_low_ball_rolls():
    game = live(at=(0, 2), defense=[(5, 0)] * 1, mate=(6, 2))
    game.wait = 0.01
    game.throw()
    game.update(0.5)
    assert game.state == FLY and game.defense == [(5, 0)]


def test_the_goalkeeper_stays_in_his_rows():
    game = live(1, at=(3, 4), keeper=(6, 2), defense=[(0, 0)])
    rows = set()
    for row in (4, 4, 0, 0, 2, 2, 4):
        game.at = 3, row
        game.move_keeper(game.at)
        rows.add(game.keeper)
    assert rows == {(6, 1), (6, 2), (6, 3)}


def test_the_halves():
    game = live()
    game.clock = 0.001
    game.update(0.1)
    assert (game.half, game.team, game.kind) == (2, 0, KICKOFF)
    game.state, game.clock = LIVE, 0.001
    game.update(0.1)
    assert game.state == OVER


def test_a_minute_is_ten_seconds():
    game = live(defense=[(6, 4)])
    game.update(10)
    assert game.clock == pytest.approx(44)


@pytest.mark.parametrize("skill", [ROOKIE, PRO])
def test_a_whole_game_ends_and_all_stay_on_the_field(skill):
    game = Soccer(skill, "2", 10, (0, 1), 4)
    while game.state != OVER:
        game.update(0.3)
        men = [game.at, game.mate, *game.taken]
        assert all(0 <= x < 7 and 0 <= y < 5 for x, y in men)
        assert len(game.defense) == 5 and game.ticks < 200_000


def decode(play):
    """What a careful listener knows: the places of all, from the guide's
    sides and heights, and from the player's own last step."""
    game = play.game
    found = {"defender": [], "keeper": [], "mate": []}
    for _, name, details, side in play.scene():
        if name in found:
            row = {"defender": game.at[1] + details[0], "keeper": details[0],
                   "mate": details[1] if name == "mate" else 0}[name]
            found[name].append((3 + side * play.turn, row))
    return found


def test_the_guide_tells_every_place(tmp_path):
    app = make_app(tmp_path)
    app.start_play("The original game", 2)
    game = app.now.game
    for team in (0, 1):
        app.now.app.chosen["Players"] = "2, taking turns"
        game.set_up(team, CORNER)
        game.state = LIVE
        found = decode(app.now)
        assert sorted(found["defender"]) == sorted(game.defense)
        assert found["keeper"] == [game.keeper]
        assert found["mate"] == [game.mate]


def test_a_player_who_only_listens_scores(tmp_path):
    """The bot goes round the defenders that it hears, on to section 1.
    There it takes a good place, and shoots at the two bells."""
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("The original game", 2)
    game, rng = app.now.game, random.Random(1)
    game.set_up(0, KICKOFF)
    app.now.show_events()
    arrows = {(1, 0): "LEFT", (-1, 0): "RIGHT", (0, 1): "UP",
              (0, -1): "DOWN", (1, 1): "HOME", (1, -1): "END",
              (-1, 1): "PAGEUP", (-1, -1): "PAGEDOWN"}
    while game.scores[0] == 0 and game.ticks < 40_000:
        app.played.clear()
        run_for(app, 0.35)
        if game.team or game.state == OVER:
            continue
        if game.state == READY and game.kind != TURNOVER \
                or heard(app, "shot_open"):
            app.key(pygame.K_SPACE)
            continue
        found = decode(app.now)
        taken = found["defender"] + found["keeper"]
        goal = (9, 2) if game.section > 1 else rng.choice(
            [(4, 2), (4, 4), (5, 3), (4, 0), (5, 1)])

        def worth(way):
            x, y = game.at[0] + way[0], game.at[1] + way[1]
            if (x, y) in taken or not 0 <= y < 5 or x > 6 \
                    and game.section == 1:
                return -99
            return -abs(goal[0] - x) - abs(goal[1] - y) * 0.3 \
                + rng.random()
        key = getattr(pygame, "K_" + arrows[max(arrows, key=worth)])
        app.key(key)
        app.key_up(key)
    assert game.scores[0] >= 1


def test_the_arrows_turn_for_home(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("The original game", 2)
    game = app.now.game
    game.team, game.state = 0, LIVE
    game.at, game.defense = (3, 2), []
    app.key(pygame.K_LEFT)               # Home runs to the left
    run_for(app, 0.1)
    assert game.at == (4, 2)
