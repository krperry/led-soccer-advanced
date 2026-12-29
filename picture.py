"""Draws LED Soccer Advanced: the handheld of 1979, and the new field."""
import pygame

import classic
import game as rules
import team
from device import CYAN, GREEN, Device
from panel import BLACK, RED, WHITE, YELLOW

GRASS = (28, 104, 52)


class Board(Device):
    CASE, TRIM = (22, 62, 42), (226, 226, 200)

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, game, names) -> None:
        self.body(surface, (230, 136, 740, 558), (232, 228, 214), radius=30)
        left, top, wide, high = 344, 214, 73, 54
        area = pygame.Rect(left, top, 7 * wide, 5 * high)
        trim = BLACK if self.contrast else GRASS
        pygame.draw.rect(surface, trim, area.inflate(90, 40),
                         border_radius=8)
        self.lens(surface, area.inflate(10, 10))
        right = game.team == 1           # Visitor attacks to the right

        def at(place):
            x = place[0] if right else 6 - place[0]
            return (left + x * wide + wide // 2,
                    top + (4 - place[1]) * high + high // 2)
        for x in (area.x - 32, area.right + 8):
            pygame.draw.rect(surface, WHITE, (x, top + 2 * high - 6, 24,
                                              high + 12), 3)
        self.lens(surface, (540, 142, 120, 58))
        self.segments_at(surface, (600, 170), f"{'U' if right else 'H'}"
                         f"{game.section}", 17)
        # the light beside the goal tells that it is near
        for section, front in ((1, True), (9, False)):
            x = area.right + 20 if front == right else area.x - 20
            self.lamp(surface, (x, top + 40), game.section == section,
                      YELLOW, 8)
        for place in game.defense:
            self.light(surface, at(place), "bars", RED, 11)
        if game.keeper:
            self.light(surface, at(game.keeper), "square", RED, 11)
        self.light(surface, at(game.mate), "ring", CYAN, 13)
        flying = game.state == classic.FLY
        self.light(surface, at(game.at), "ring" if flying or
                   game.state == classic.LOOSE else "dot", YELLOW, 13)
        if game.ball:
            self.light(surface, at(game.ball), "diamond", WHITE, 9)
        ink = WHITE if self.contrast else (28, 48, 36)
        for x, name, score in ((264, names[1], game.scores[1]),
                               (936, names[0], game.scores[0])):
            self.text(surface, name, (x + (6 if x < 500 else -6), 170), 14,
                      ink)
            self.segments_at(surface, (x, 206), str(score), 17)
        for x, y, w, label, key, lit in (
                (256, 540, 130, "LOW/HIGH  H", pygame.K_h, game.high),
                (396, 540, 130, "MATE  TAB", pygame.K_TAB, game.with_mate),
                (256, 606, 130, "PASS  P", pygame.K_p, False),
                (396, 606, 130, "SHOOT", pygame.K_SPACE, False),
                (650, 580, 90, "<", pygame.K_LEFT, False),
                (748, 540, 90, "UP", pygame.K_UP, False),
                (748, 614, 90, "DOWN", pygame.K_DOWN, False),
                (846, 580, 90, ">", pygame.K_RIGHT, False)):
            self.key(surface, (x, y, w, 54), label, key, size=16, lit=lit)

    # ---- the new games ---------------------------------------------------
    def pitch(self, surface, game, names) -> None:
        left, top, wide, high = 138, 206, 66, 50
        area = pygame.Rect(left, top, 13 * wide, 9 * high)
        pygame.draw.rect(surface, BLACK if self.contrast else GRASS, area)
        pygame.draw.rect(surface, WHITE, area, 3)
        pygame.draw.line(surface, WHITE, (area.centerx, top),
                         (area.centerx, area.bottom), 2)
        pygame.draw.circle(surface, WHITE, area.center, 74, 2)

        def at(place):
            x = place[0] if game.team == 0 else 12 - place[0]
            return (left + x * wide + wide // 2,
                    top + (8 - place[1]) * high + high // 2)
        for x in (area.x - 34, area.right):
            pygame.draw.rect(surface, WHITE, (x, top + 3 * high, 34,
                                              3 * high), 3)
            box = (area.x if x < area.x else area.right - 2 * wide,
                   top + 2 * high, 2 * wide, 5 * high)
            pygame.draw.rect(surface, WHITE, box, 2)
        for i, place in enumerate(game.defense):
            you = i == game.you and game.you_defend
            self.light(surface, at(place), "square" if you else "bars",
                       GREEN if you else RED, 12)
        self.light(surface, at((rules.LINE, game.keeper)), "square",
                   GREEN if game.you_keep else RED, 14)
        for i, place in enumerate(game.attack):
            mine = i == game.holder
            self.light(surface, at(place), "dot" if mine else "ring",
                       YELLOW if mine else CYAN, 14)
            if i == game.chosen and not mine:
                self.light(surface, at(place), "diamond", CYAN, 6)
            if not mine and game.state == team.LIVE and game.lane_open(i):
                self.text(surface, "OPEN", (at(place)[0], at(place)[1] - 23),
                          14, YELLOW)
        if game.ball:
            self.light(surface, at(game.ball), "diamond", WHITE, 9)
        if game.state == team.METER or game.alone_shot:
            self.light(surface, at((13, rules.PARTS[game.aim])), "frame",
                       YELLOW, 14)
        safe = [i for i in range(rules.SAFE) if game.reaches(i + 1)]
        self.bar(surface, (1094, 210, 34, 440), game.light, team.LIGHTS,
                 safe, "")
        if game.practice:
            self.text(surface, f"{game.good} OF {game.tried}", (600, 166),
                      28, YELLOW)
        else:
            for x, name, score in ((250, names[0], game.scores[0]),
                                   (950, names[1], game.scores[1])):
                self.text(surface, name, (x - 70, 168), 20)
                self.segments_at(surface, (x + 40, 168), str(score), 22)
            if game.kind == "match":
                self.segments_at(surface, (600, 168),
                                 f"{int(game.clock + 0.999):3d}", 20)
        for i, (key, name) in enumerate(((pygame.K_p, "P  PASS"),
                                         (pygame.K_TAB, "TAB"))):
            self.key(surface, (450 + i * 155, 664, 145, 30), name, key,
                     size=17)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, GRASS, (0, 0, 1024, 1024), border_radius=180)
    pygame.draw.line(big, WHITE, (512, 40), (512, 984), 16)
    pygame.draw.circle(big, WHITE, (512, 512), 380, 16)
    pygame.draw.circle(big, WHITE, (512, 512), 270)
    patch = [(512, 400), (618, 478), (578, 602), (446, 602), (406, 478)]
    pygame.draw.polygon(big, BLACK, patch)
    for (x, y) in patch:
        end = 512 + (x - 512) * 2.3, 512 + (y - 512) * 2.3
        pygame.draw.line(big, BLACK, (x, y), end, 18)
    pygame.draw.circle(big, RED, (160, 160), 76)
    pygame.draw.circle(big, YELLOW, (864, 864), 76)
