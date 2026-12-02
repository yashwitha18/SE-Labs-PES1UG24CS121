import pygame

from game.player import Player
from game.world import generate_platforms, draw_lava

WIDTH, HEIGHT = 500, 640
FPS = 60
BG = (20, 15, 30)
GROUND_Y = HEIGHT + 200
SURGE_INTERVAL = 8 * FPS
SURGE_DURATION = 2 * FPS
SURGE_BONUS = 0.9
MIN_LAVA_SPEED = 0.4
MAX_DANGER_SPEED = 2.1


class GameEngine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Lava Escape")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("monospace", 24, bold=True)
        self.small_font = pygame.font.SysFont("monospace", 15, bold=True)
        self.big_font = pygame.font.SysFont("monospace", 42, bold=True)
        self.reset()

    def reset(self):
        self.platforms = generate_platforms(WIDTH, GROUND_Y)
        self.player = Player(WIDTH // 2 - 16, GROUND_Y - 50)
        self.cam_y = 0
        self.lava_y = GROUND_Y + 60
        self.base_lava_rise = 0.4
        self.lava_rise = self.base_lava_rise
        self.surge_remaining = 0
        self.score = 0
        self.game_over = False
        self.won = False
        self.top_y = self.platforms[-1].rect.y
        self.frame = 0

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                self.reset()
        return True

    def update(self):
        if self.game_over or self.won:
            return
        keys = pygame.key.get_pressed()
        self.player.update(keys, self.platforms, WIDTH)
        target = self.player.rect.centery - HEIGHT // 2
        if target < self.cam_y:
            self.cam_y = target
        for platform in self.platforms:
            platform.update()
        self.platforms = [platform for platform in self.platforms if not platform.broken]

        if self.frame > 0 and self.frame % SURGE_INTERVAL == 0:
            self.surge_remaining = SURGE_DURATION
        surge_active = self.surge_remaining > 0
        self.lava_rise = min(1.2, self.base_lava_rise) + (SURGE_BONUS if surge_active else 0)
        self.lava_y -= self.lava_rise
        self.base_lava_rise = min(1.2, self.base_lava_rise + 0.0003)
        if self.surge_remaining > 0:
            self.surge_remaining -= 1

        self.score = max(0, (GROUND_Y - self.player.rect.y) // 10)
        self.frame += 1
        if self.player.rect.bottom >= self.lava_y:
            self.game_over = True
        if self.player.rect.top <= self.top_y - 20:
            self.won = True

    def draw(self):
        self.screen.fill(BG)
        for platform in self.platforms:
            platform.draw(self.screen, self.cam_y, self.frame)
        self.player.draw(self.screen, self.cam_y)
        draw_lava(self.screen, self.lava_y, self.cam_y, WIDTH, HEIGHT, self.frame)
        score = self.font.render(f"Height: {self.score}m  R=Restart", True, (220, 200, 180))
        self.screen.blit(score, (8, 10))
        self._draw_danger_meter()
        if self.game_over:
            self._msg("LAVA GOT YOU!", (220, 80, 40))
        if self.won:
            self._msg("ESCAPED!", (80, 220, 100))
        pygame.display.flip()

    def _draw_danger_meter(self):
        x, y, width, height = WIDTH - 162, 15, 148, 16
        speed = self.lava_rise
        danger = max(0.0, min(1.0, (speed - MIN_LAVA_SPEED) / (MAX_DANGER_SPEED - MIN_LAVA_SPEED)))
        fill_width = round(width * danger)
        color = (80 + round(175 * danger), 210 - round(145 * danger), 55)
        pygame.draw.rect(self.screen, (55, 50, 65), (x, y, width, height), border_radius=5)
        if fill_width:
            pygame.draw.rect(self.screen, color, (x, y, fill_width, height), border_radius=5)
        pygame.draw.rect(self.screen, (230, 220, 210), (x, y, width, height), 1, border_radius=5)
        label = self.small_font.render(f"LAVA {speed:.1f} m/s", True, (240, 225, 210))
        self.screen.blit(label, (x, y + height + 4))
        if self.surge_remaining > 0:
            surge = self.small_font.render("SURGE!", True, (255, 105, 55))
            self.screen.blit(surge, (x + width - surge.get_width(), y + height + 4))

    def _msg(self, text, color):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        message = self.big_font.render(text, True, color)
        restart = self.font.render("Press R to Play Again", True, (200, 200, 200))
        self.screen.blit(message, (WIDTH // 2 - message.get_width() // 2, HEIGHT // 2 - 40))
        self.screen.blit(restart, (WIDTH // 2 - restart.get_width() // 2, HEIGHT // 2 + 20))

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
