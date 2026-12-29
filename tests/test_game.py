"""The new games: passes, aimed shots, the goalkeeper and offside."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from fields import PEOPLE, TWO
from game import EXTRA, MOST, PARTS, PENALTIES, SAFE, Pitch
from team import LIVE, LOOSE, METER, OVER, READY, SHOT


def live(kind="match", at=(9, 4), mates=((5, 7), (5, 1)), defense=(),
         **how):
    game = Pitch(kind, **how)
    game.start()
    game.attack = [at, *mates]
    game.defense = list(defense)
    game.waits, game.reach = [99] * len(defense), [0] * len(defense)
    game.mate_wait = game.keeper_wait = 99
    game.take_events()
    return game


def shot(game, light, aim):
    game.press_shot()
    assert game.state == METER
    game.aim, game.light = aim, light
    game.release()
    assert game.state == SHOT


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_a_pass_and_the_next_team_mate():
    game = live(at=(6, 4))
    game.choose()
    assert game.chosen == 2
    game.throw()
    game.update(1)
    assert game.at == (5, 1)


def test_a_goal_past_a_slow_goalkeeper():
    game = live(at=(10, 4))
    game.rng.uniform = lambda a, b: 9
    shot(game, SAFE, 0)
    game.update(1)
    assert game.scores == [1, 0] and game.team == 1
    assert game.attack[0] == (6, 4)      # from the middle again


def test_the_goalkeeper_saves_what_comes_to_it():
    game = live(at=(10, 4))
    shot(game, SAFE, 1)
    game.update(1)
    assert game.scores == [0, 0] and game.team == 1


@pytest.mark.parametrize("light, why", [(1, "loose"), (9, "over")])
def test_too_weak_and_too_hard(light, why):
    game = live(at=(7, 4))
    shot(game, light, 1)
    for _ in range(200):
        game.tick()
        if game.state != SHOT:
            break
    if why == "loose":
        assert game.state == LOOSE
    else:
        assert ("shot over", 0, "over") in game.events


def test_a_defender_blocks_a_shot():
    game = live(at=(8, 4), defense=[(10, 4)])
    assert game.way_blocked(1)
    shot(game, 7, 1)
    game.update(0.4)
    assert "blocked" in kinds(game)


def test_offside_is_a_choice():
    for rule in (False, True):
        game = live(at=(7, 4), mates=((11, 6), (5, 1)), offside=rule,
                    defense=[(9, 1), (8, 2), (9, 2)])
        game.throw(1)
        assert (("turnover", "offside") in game.events) == rule


def test_the_goalkeeper_stays_in_the_goal():
    game = Pitch(robots=(0, 1), seed=5)
    for _ in range(400):
        game.update(0.1)
        assert game.keeper in PARTS
        assert all(game.inside(p) for p in (*game.attack, *game.defense))


def test_halves_and_extra_time():
    game = live()
    game.clock = 0.01
    game.tick()
    assert game.half == 2 and game.team == 1
    game.start()
    game.clock = 0.01
    game.tick()
    assert game.half == 3 and game.clock == EXTRA
    game.start()
    game.attack[0] = 10, 4
    game.keeper_wait = 99
    game.rng.uniform = lambda a, b: 9
    shot(game, SAFE, 0)
    game.update(1)
    assert game.state == OVER            # the next goal wins


def test_penalties_end_when_one_side_cannot_catch_up():
    game = Pitch("penalties")
    game.shots, game.scores, game.team = [3, 2], [3, 0], 1
    game.start()
    shot(game, 10, 1)
    game.update(2)
    assert game.state == OVER
    game = Pitch("penalties")
    game.shots, game.team = [MOST, MOST - 1], 1
    game.start()
    shot(game, 10, 1)
    game.update(2)
    assert game.state == OVER and PENALTIES < MOST


def test_a_person_is_the_goalkeeper(tmp_path):
    """The bot goes to the height of the note after the kick."""
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("Goalkeeper practice", 3)
    game = app.now.game
    while game.state != OVER:
        app.played.clear()
        run_for(app, 0.02)
        shots = heard(app, "shot")
        if shots:
            run_for(app, 0.12)           # a person needs a moment
            part = shots[0][2]
            if part != 4:
                key = pygame.K_UP if part > 4 else pygame.K_DOWN
                app.key(key)
                app.key_up(key)
    assert game.good >= 6


def test_a_player_who_only_listens_scores(tmp_path):
    """The bot aims away from the wobble, and lets go at a late bell."""
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play("Shooting practice", 3)
    game = app.now.game
    while game.state != OVER:
        assert game.state == READY
        app.played.clear()
        app.key(pygame.K_SPACE)
        app.key(pygame.K_UP)
        app.key_up(pygame.K_UP)
        for _ in range(150):
            run_for(app, 0.01)
            bells = [e[2] for e in heard(app, "meter") if e[3]]
            if len(bells) and bells[-1] == SAFE:
                break
        app.key_up(pygame.K_SPACE)
        run_for(app, 3)
    assert game.good >= 2


def test_two_players_share_the_keys(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option(PEOPLE, TWO)
    app.start_play("Match", 4)
    app.key(pygame.K_SPACE)
    game = app.now.game
    assert game.state == LIVE
    game.waits = [99] * 3
    at, guard = game.at, game.defense[game.you]
    app.key(pygame.K_RIGHT)
    app.key(pygame.K_w)
    run_for(app, 0.1)
    assert game.at == (at[0] + 1, at[1])
    assert game.defense[game.you] == (guard[0], guard[1] + 1)


@pytest.mark.parametrize("kind", ["match", "race", "penalties", "triangles",
                                  "shooting", "keeper"])
def test_whole_games_end(kind):
    game = Pitch(kind, 30, 4, True, 1, (0, 1), 2)
    while game.state != OVER:
        game.update(5)
        assert game.ticks < 400_000
