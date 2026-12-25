import os
import random
import sys

import pygame


WIDTH, HEIGHT = 720, 540
CELL_SIZE = 24
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE
FPS = 10

BLACK = (10, 18, 30)
DARK = (24, 36, 58)
PANEL = (18, 32, 48)
SNAKE_COLOR = (67, 233, 123)
SNAKE_HEAD = (35, 180, 90)
FOOD_COLOR = (255, 107, 107)
TEXT = (240, 245, 255)
ACCENT = (91, 185, 255)


class SnakeGame:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Snake Quest")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Segoe UI", 24)
        self.small_font = pygame.font.SysFont("Segoe UI", 18)
        self.title_font = pygame.font.SysFont("Segoe UI", 46, bold=True)
        self.score_font = pygame.font.SysFont("Segoe UI", 28, bold=True)
        self.high_score = self.load_high_score()
        self.reset_game()
        self.state = "start"

    def load_high_score(self):
        path = os.path.join(os.path.dirname(__file__), "snake_highscore.txt")
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as handle:
                    return int(handle.read().strip())
            except ValueError:
                return 0
        return 0

    def save_high_score(self):
        path = os.path.join(os.path.dirname(__file__), "snake_highscore.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(str(self.high_score))

    def reset_game(self):
        self.snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.game_speed = FPS
        self.spawn_food()

    def spawn_food(self):
        while True:
            position = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1),
            )
            if position not in self.snake:
                self.food = position
                break

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if self.state == "start":
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.state = "playing"
                    continue

                if self.state == "game_over":
                    if event.key in (pygame.K_RETURN, pygame.K_r):
                        self.reset_game()
                        self.state = "playing"
                    continue

                if event.key == pygame.K_p:
                    self.state = "paused"
                    continue

                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    candidate = (-1, 0)
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    candidate = (1, 0)
                elif event.key == pygame.K_UP or event.key == pygame.K_w:
                    candidate = (0, -1)
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    candidate = (0, 1)
                else:
                    continue

                if candidate != (-self.direction[0], -self.direction[1]):
                    self.next_direction = candidate

    def update(self):
        if self.state != "playing":
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        if (
            new_head[0] < 0
            or new_head[0] >= GRID_WIDTH
            or new_head[1] < 0
            or new_head[1] >= GRID_HEIGHT
            or new_head in self.snake
        ):
            self.state = "game_over"
            if self.score > self.high_score:
                self.high_score = self.score
                self.save_high_score()
            return

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 1
            self.game_speed = min(FPS + self.score, 16)
            self.spawn_food()
        else:
            self.snake.pop()

    def draw_background(self):
        self.screen.fill(BLACK)
        pygame.draw.rect(self.screen, PANEL, (20, 20, WIDTH - 40, HEIGHT - 40), border_radius=20)
        for row in range(GRID_HEIGHT):
            for col in range(GRID_WIDTH):
                x = 40 + col * CELL_SIZE
                y = 80 + row * CELL_SIZE
                pygame.draw.rect(self.screen, (16, 24, 38), (x, y, CELL_SIZE, CELL_SIZE), border_radius=4)

    def draw_board(self):
        for index, segment in enumerate(self.snake):
            x = 40 + segment[0] * CELL_SIZE
            y = 80 + segment[1] * CELL_SIZE
            color = SNAKE_HEAD if index == 0 else SNAKE_COLOR
            pygame.draw.rect(self.screen, color, (x, y, CELL_SIZE, CELL_SIZE), border_radius=6)

        food_x = 40 + self.food[0] * CELL_SIZE
        food_y = 80 + self.food[1] * CELL_SIZE
        pygame.draw.rect(self.screen, FOOD_COLOR, (food_x, food_y, CELL_SIZE, CELL_SIZE), border_radius=6)

    def draw_header(self):
        title = self.title_font.render("Snake Quest", True, TEXT)
        self.screen.blit(title, (40, 24))

        score_text = self.font.render(f"Score: {self.score}", True, ACCENT)
        high_text = self.font.render(f"Best: {self.high_score}", True, TEXT)
        self.screen.blit(score_text, (40, 510))
        self.screen.blit(high_text, (220, 510))
        hint = self.small_font.render("Arrows/WASD • P pause • Enter restart", True, (180, 190, 210))
        self.screen.blit(hint, (410, 510))

    def draw_overlay(self, title, subtitle, action):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((5, 8, 16, 190))
        self.screen.blit(overlay, (0, 0))

        title_surf = self.title_font.render(title, True, TEXT)
        subtitle_surf = self.font.render(subtitle, True, (220, 230, 240))
        action_surf = self.small_font.render(action, True, ACCENT)

        self.screen.blit(title_surf, (WIDTH // 2 - title_surf.get_width() // 2, 170))
        self.screen.blit(subtitle_surf, (WIDTH // 2 - subtitle_surf.get_width() // 2, 250))
        self.screen.blit(action_surf, (WIDTH // 2 - action_surf.get_width() // 2, 300))

    def draw(self):
        self.draw_background()
        self.draw_header()
        self.draw_board()

        if self.state == "start":
            self.draw_overlay("Snake Quest", "A sleek, speedy arcade classic.", "Press Enter or Space to begin")
        elif self.state == "paused":
            self.draw_overlay("Paused", "Take a breath and continue when ready.", "Press P to resume")
        elif self.state == "game_over":
            self.draw_overlay("Game Over", f"Final score: {self.score}", "Press Enter or R to play again")

    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(self.game_speed)


if __name__ == "__main__":
    SnakeGame().run()
