from __future__ import annotations

import pygame

from .audio import Sfx
from .constants import (
    ACCENT,
    BG,
    DASH_TIME_LIMIT,
    FPS,
    GOOD,
    HANDWASH_TARGET,
    HEIGHT,
    PANEL,
    PLAYER_SPEED,
    PROMPT_DURATION,
    SOFT_RED,
    TEXT,
    TITLE,
    WARN,
    WHITE,
    WIDTH,
)
from .sprites import draw_character, draw_hand_icon, draw_toilet


def render_text(surface: pygame.Surface, text: str, font: pygame.font.Font, color: tuple[int, int, int], x: int, y: int, center: bool = False) -> None:
    img = font.render(text, True, color)
    rect = img.get_rect(center=(x, y)) if center else img.get_rect(topleft=(x, y))
    surface.blit(img, rect)


def draw_panel(surface: pygame.Surface, rect: pygame.Rect) -> None:
    pygame.draw.rect(surface, PANEL, rect, border_radius=18)
    pygame.draw.rect(surface, ACCENT, rect, 3, border_radius=18)


def run_game() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    font_h = pygame.font.SysFont("arial", 42, bold=True)
    font_m = pygame.font.SysFont("arial", 30, bold=True)
    font_s = pygame.font.SysFont("arial", 24)

    sfx = Sfx()
    sfx.setup()

    scene = "intro"
    running = True

    feeling_level = 0
    prompt_timer = 0.0

    player = pygame.Vector2(120, 420)
    toilet_rect = pygame.Rect(WIDTH - 180, 320, 100, 140)
    dash_time_left = DASH_TIME_LIMIT

    wash_count = 0

    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if scene == "intro" and event.key == pygame.K_SPACE:
                    scene = "feeling"
                elif scene == "feeling" and event.key == pygame.K_SPACE:
                    feeling_level = min(5, feeling_level + 1)
                    sfx.play_ok()
                    if feeling_level >= 5:
                        scene = "dash"
                elif scene == "wash" and event.key == pygame.K_SPACE:
                    wash_count = min(HANDWASH_TARGET, wash_count + 1)
                    sfx.play_tick()
                    if wash_count >= HANDWASH_TARGET:
                        scene = "done"
                        sfx.play_win()
                elif scene == "done" and event.key == pygame.K_r:
                    scene = "intro"
                    feeling_level = 0
                    player.update(120, 420)
                    dash_time_left = DASH_TIME_LIMIT
                    wash_count = 0

        keys = pygame.key.get_pressed()
        if scene == "dash":
            if keys[pygame.K_LEFT]:
                player.x -= PLAYER_SPEED
            if keys[pygame.K_RIGHT]:
                player.x += PLAYER_SPEED
            if keys[pygame.K_UP]:
                player.y -= PLAYER_SPEED
            if keys[pygame.K_DOWN]:
                player.y += PLAYER_SPEED

            player.x = max(40, min(WIDTH - 40, player.x))
            player.y = max(110, min(HEIGHT - 40, player.y))

            dash_time_left -= dt
            if dash_time_left <= 0:
                scene = "intro"
                feeling_level = 0
                player.update(120, 420)
                dash_time_left = DASH_TIME_LIMIT
                prompt_timer = PROMPT_DURATION

            if toilet_rect.collidepoint(player.x, player.y):
                scene = "wash"
                sfx.play_ok()

        if prompt_timer > 0:
            prompt_timer -= dt

        screen.fill(BG)

        if scene == "intro":
            draw_panel(screen, pygame.Rect(50, 50, WIDTH - 100, HEIGHT - 100))
            render_text(screen, "UnPotty & Potty: Ready-to-Go Adventure", font_h, TEXT, WIDTH // 2, 130, center=True)
            render_text(screen, "Help the kid notice body signals and reach the potty in time.", font_s, TEXT, WIDTH // 2, 210, center=True)
            render_text(screen, "Then wash hands for a clean finish.", font_s, TEXT, WIDTH // 2, 245, center=True)
            draw_character(screen, WIDTH // 2, 340, mood="neutral")
            render_text(screen, "Press SPACE to start", font_m, ACCENT, WIDTH // 2, 520, center=True)
            if prompt_timer > 0:
                render_text(screen, "Time ran out. Let's try again!", font_s, SOFT_RED, WIDTH // 2, 560, center=True)

        elif scene == "feeling":
            draw_panel(screen, pygame.Rect(60, 60, WIDTH - 120, HEIGHT - 120))
            render_text(screen, "Feeling Meter", font_h, TEXT, WIDTH // 2, 120, center=True)
            render_text(screen, "Press SPACE each time the tummy says: 'I need to go!'.", font_s, TEXT, WIDTH // 2, 175, center=True)
            pygame.draw.rect(screen, WHITE, (170, 270, 660, 56), border_radius=18)
            pygame.draw.rect(screen, ACCENT, (170, 270, 660, 56), 3, border_radius=18)
            pygame.draw.rect(screen, WARN if feeling_level < 5 else GOOD, (170, 270, int(660 * (feeling_level / 5)), 56), border_radius=18)
            render_text(screen, f"Signals noticed: {feeling_level}/5", font_m, TEXT, WIDTH // 2, 360, center=True)
            mood = "worried" if feeling_level < 5 else "happy"
            draw_character(screen, WIDTH // 2, 430, mood=mood)
            if feeling_level < 5:
                render_text(screen, "Keep going! Press SPACE again.", font_s, ACCENT, WIDTH // 2, 550, center=True)
            else:
                render_text(screen, "Great! Time to head to the potty.", font_s, GOOD, WIDTH // 2, 550, center=True)

        elif scene == "dash":
            draw_panel(screen, pygame.Rect(30, 30, WIDTH - 60, HEIGHT - 60))
            render_text(screen, "Potty Dash", font_h, TEXT, WIDTH // 2, 80, center=True)
            render_text(screen, f"Time left: {dash_time_left:0.1f}s", font_m, SOFT_RED if dash_time_left < 5 else TEXT, WIDTH - 220, 80, center=True)
            render_text(screen, "Use arrow keys to reach the potty.", font_s, TEXT, 110, 120)

            draw_toilet(screen, toilet_rect.centerx, toilet_rect.centery)
            render_text(screen, "Potty", font_s, ACCENT, toilet_rect.centerx, toilet_rect.bottom + 24, center=True)
            draw_character(screen, int(player.x), int(player.y), mood="worried")

        elif scene == "wash":
            draw_panel(screen, pygame.Rect(50, 60, WIDTH - 100, HEIGHT - 120))
            render_text(screen, "Clean Hands Finale", font_h, TEXT, WIDTH // 2, 120, center=True)
            render_text(screen, "Press SPACE five times to wash hands really well.", font_s, TEXT, WIDTH // 2, 175, center=True)
            draw_hand_icon(screen, WIDTH // 2 - 35, 300, bubbles=wash_count)
            render_text(screen, f"Wash steps: {wash_count}/{HANDWASH_TARGET}", font_m, ACCENT, WIDTH // 2, 410, center=True)

        elif scene == "done":
            draw_panel(screen, pygame.Rect(60, 80, WIDTH - 120, HEIGHT - 160))
            render_text(screen, "Well done!", font_h, GOOD, WIDTH // 2, 170, center=True)
            render_text(screen, "You listened to your body, got to the potty, and cleaned up.", font_s, TEXT, WIDTH // 2, 250, center=True)
            render_text(screen, "Great job — UnPotty completed!", font_m, ACCENT, WIDTH // 2, 310, center=True)
            draw_character(screen, WIDTH // 2, 410, mood="happy")
            render_text(screen, "Press R to play again or Esc to exit.", font_s, TEXT, WIDTH // 2, 535, center=True)

        pygame.display.flip()

    pygame.quit()
