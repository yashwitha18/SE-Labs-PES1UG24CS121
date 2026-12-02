import math
import random

import pygame

PLATFORM_COLOR = (100, 80, 50)
LAVA_COLOR = (220, 60, 20)
CRUMBLE_COLOR = (184, 112, 68)
CRUMBLE_FRAMES = 48


class Platform:
    def __init__(self, rect, kind="normal"):
        self.rect = rect
        self.kind = kind
        self.crumble_frames = None
        self.broken = False

    def land(self):
        if self.kind == "crumbling" and self.crumble_frames is None:
            self.crumble_frames = CRUMBLE_FRAMES

    def update(self):
        if self.crumble_frames is not None and not self.broken:
            self.crumble_frames -= 1
            if self.crumble_frames <= 0:
                self.broken = True

    def draw(self, screen, cam_y, frame):
        if self.broken:
            return
        rect = self.rect.move(0, -int(cam_y))
        color = CRUMBLE_COLOR if self.kind == "crumbling" else PLATFORM_COLOR
        if self.kind == "crumbling" and self.crumble_frames is not None:
            # A short, visible shake warns the player before the ledge disappears.
            rect.x += round(math.sin(frame * 1.7) * 3)
        pygame.draw.rect(screen, color, rect, border_radius=4)
        if self.kind == "crumbling" and self.crumble_frames is not None:
            pygame.draw.line(screen, (245, 205, 130), rect.midtop, rect.midbottom, 2)


def generate_platforms(width, base_y, count=30):
    platforms = [Platform(pygame.Rect(0, base_y, width, 20))]
    y = base_y - 110
    for _ in range(count):
        platform_width = random.randint(80, 200)
        x = random.randint(0, width - platform_width)
        kind = "crumbling" if random.random() < 0.24 else "normal"
        platforms.append(Platform(pygame.Rect(x, y, platform_width, 16), kind))
        y -= random.randint(80, 130)
    return platforms


def draw_lava(screen, lava_y, cam_y, width, height, frame):
    ly = int(lava_y - cam_y)
    if ly < height:
        points = [(0, ly)]
        for x in range(0, width + 20, 20):
            points.append((x, ly + int(math.sin(x * 0.08 + frame * 0.1) * 8)))
        points.extend([(width, height), (0, height)])
        pygame.draw.polygon(screen, LAVA_COLOR, points)
        glow = pygame.Surface((width, 30), pygame.SRCALPHA)
        for i in range(15):
            pygame.draw.line(glow, (255, 100, 0, max(0, 60 - i * 4)), (0, i), (width, i), 1)
        screen.blit(glow, (0, ly - 15))
