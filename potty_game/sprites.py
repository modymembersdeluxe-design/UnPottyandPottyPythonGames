import pygame


def draw_character(surface: pygame.Surface, x: int, y: int, mood: str = "neutral") -> None:
    skin = (255, 224, 189)
    shirt = (104, 149, 255)
    shorts = (89, 101, 140)
    eye = (20, 20, 20)

    # Head + body
    pygame.draw.circle(surface, skin, (x, y), 34)
    pygame.draw.rect(surface, shirt, (x - 30, y + 34, 60, 64), border_radius=12)
    pygame.draw.rect(surface, shorts, (x - 28, y + 88, 24, 34), border_radius=6)
    pygame.draw.rect(surface, shorts, (x + 4, y + 88, 24, 34), border_radius=6)

    # Arms
    pygame.draw.line(surface, skin, (x - 30, y + 52), (x - 58, y + 76), 8)
    pygame.draw.line(surface, skin, (x + 30, y + 52), (x + 58, y + 76), 8)

    # Eyes
    pygame.draw.circle(surface, eye, (x - 10, y - 8), 3)
    pygame.draw.circle(surface, eye, (x + 10, y - 8), 3)

    # Mouth by mood
    if mood == "happy":
        pygame.draw.arc(surface, eye, (x - 14, y + 2, 28, 14), 0.1, 3.04, 2)
    elif mood == "worried":
        pygame.draw.arc(surface, eye, (x - 13, y + 10, 26, 10), 3.2, 6.1, 2)
    else:
        pygame.draw.line(surface, eye, (x - 10, y + 10), (x + 10, y + 10), 2)


def draw_toilet(surface: pygame.Surface, x: int, y: int) -> pygame.Rect:
    porcelain = (240, 244, 250)
    shade = (197, 210, 230)

    base = pygame.Rect(x - 32, y + 16, 64, 64)
    bowl = pygame.Rect(x - 38, y - 8, 76, 34)
    tank = pygame.Rect(x - 30, y - 42, 60, 34)

    pygame.draw.rect(surface, shade, base, border_radius=10)
    pygame.draw.ellipse(surface, porcelain, bowl)
    pygame.draw.rect(surface, porcelain, tank, border_radius=8)
    pygame.draw.ellipse(surface, shade, (x - 24, y, 48, 18))
    return pygame.Rect(x - 42, y - 42, 84, 122)


def draw_hand_icon(surface: pygame.Surface, x: int, y: int, bubbles: int = 0) -> None:
    hand = (255, 224, 189)
    soap = (227, 249, 255)

    pygame.draw.rect(surface, hand, (x, y, 70, 34), border_radius=12)
    for i in range(4):
        pygame.draw.rect(surface, hand, (x + 6 + i * 16, y - 20, 12, 24), border_radius=6)

    for i in range(bubbles):
        px = x + 10 + (i * 17) % 60
        py = y - 28 - (i * 11) % 24
        pygame.draw.circle(surface, soap, (px, py), 6)
