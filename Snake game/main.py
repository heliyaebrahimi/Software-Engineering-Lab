import random
import sys
import pygame

pygame.init()

# اندازه پنجره و تنظیمات اصلی بازی
WIDTH, HEIGHT = 800, 600
CELL = 25
COLS, ROWS = WIDTH // CELL, HEIGHT // CELL
FPS = 7  # سرعت حرکت مار (تعداد خانه در ثانیه)

BLACK = (0, 0, 0)
WHITE = (245, 245, 245)
RED = (235, 45, 55)
GREEN = (40, 190, 75)
DARK_GREEN = (20, 130, 55)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

# برای نمایش ایموجی‌ها، در صورت وجود از فونت‌های مناسب سیستم استفاده می‌شود.
def get_font(size, emoji=False):
    candidates = (
        ["seguiemj.ttf", "Segoe UI Emoji", "Noto Color Emoji",
         "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"]
        if emoji else
        ["arial.ttf", "DejaVuSans.ttf", "Arial"]
    )
    for name in candidates:
        try:
            return pygame.font.SysFont(name, size)
        except Exception:
            pass
    return pygame.font.Font(None, size)

score_font = get_font(30)
button_font = get_font(27)
over_font = get_font(64)
FRUITS = [
    ("🍏", 2),
    ("🍎", 4),
    ("🍉", 10),
    ("🍓", 15),
    ("🍌", 20),
    ("🍊", 25),
    ("🍑", 50),
]


def draw_fruit(fruit):
    """میوه‌ها با شکل‌های خود Pygame رسم می‌شوند تا روی همه سیستم‌ها دیده شوند."""
    if fruit is None:
        return
    kind = fruit["emoji"]
    x, y = fruit["position"]
    cx = x * CELL + CELL // 2
    cy = y * CELL + CELL // 2

    if kind in ("🍏", "🍎"):
        color = (105, 195, 55) if kind == "🍏" else (225, 45, 55)
        pygame.draw.circle(screen, color, (cx - 3, cy), 8)
        pygame.draw.circle(screen, color, (cx + 4, cy), 8)
        pygame.draw.line(screen, (95, 65, 35), (cx, cy - 7), (cx + 1, cy - 11), 2)
        pygame.draw.ellipse(screen, (70, 180, 75), (cx + 1, cy - 12, 8, 4))
    elif kind == "🍉":
        pygame.draw.polygon(screen, (45, 155, 75), [(cx - 10, cy + 7), (cx + 10, cy + 7), (cx, cy - 9)])
        pygame.draw.polygon(screen, (235, 65, 75), [(cx - 7, cy + 5), (cx + 7, cy + 5), (cx, cy - 6)])
        for dx, dy in [(-3, 0), (3, 0), (0, -3)]:
            pygame.draw.ellipse(screen, (35, 35, 35), (cx + dx - 1, cy + dy, 2, 4))
    elif kind == "🍓":
        pygame.draw.circle(screen, (225, 45, 75), (cx, cy - 2), 7)
        pygame.draw.polygon(screen, (225, 45, 75), [(cx - 7, cy), (cx + 7, cy), (cx, cy + 10)])
        pygame.draw.polygon(screen, (55, 165, 75), [(cx - 7, cy - 7), (cx, cy - 5), (cx + 7, cy - 7), (cx, cy - 1)])
        for dx, dy in [(-3, 1), (3, 1), (0, 5)]:
            pygame.draw.circle(screen, (255, 220, 100), (cx + dx, cy + dy), 1)
    elif kind == "🍌":
        pygame.draw.arc(screen, (245, 205, 55), (cx - 11, cy - 9, 23, 21), 0.25, 2.85, 7)
        pygame.draw.arc(screen, (255, 235, 120), (cx - 8, cy - 6, 17, 15), 0.25, 2.85, 2)
        pygame.draw.circle(screen, (115, 80, 35), (cx - 9, cy + 5), 2)
    elif kind == "🍊":
        pygame.draw.circle(screen, (245, 145, 30), (cx, cy), 9)
        pygame.draw.circle(screen, (255, 185, 65), (cx - 2, cy - 2), 3)
        pygame.draw.ellipse(screen, (65, 165, 70), (cx + 1, cy - 12, 8, 4))
    else:  # 🍑 هلو
        pygame.draw.circle(screen, (245, 145, 135), (cx - 3, cy), 8)
        pygame.draw.circle(screen, (255, 185, 125), (cx + 4, cy), 8)
        pygame.draw.line(screen, (190, 90, 90), (cx + 1, cy - 6), (cx + 1, cy + 7), 1)
        pygame.draw.ellipse(screen, (70, 165, 75), (cx + 1, cy - 12, 8, 4))


def random_empty_position(snake):
    occupied = set(snake)
    available = [
        (x, y)
        for x in range(COLS)
        for y in range(ROWS)
        if (x, y) not in occupied
    ]
    return random.choice(available) if available else None


def new_fruit(snake):
    position = random_empty_position(snake)
    if position is None:
        return None
    emoji, points = random.choice(FRUITS)
    return {"position": position, "emoji": emoji, "points": points}


def draw_button(text, rect, mouse_pos):
    hovered = rect.collidepoint(mouse_pos)
    color = (75, 75, 75) if hovered else (45, 45, 45)
    pygame.draw.rect(screen, color, rect, border_radius=9)
    pygame.draw.rect(screen, WHITE, rect, width=2, border_radius=9)
    label = button_font.render(text, True, WHITE)
    screen.blit(label, label.get_rect(center=rect.center))


def draw_snake(snake):
    for index, (x, y) in enumerate(snake):
        color = GREEN if index == 0 else DARK_GREEN
        pygame.draw.rect(
            screen,
            color,
            (x * CELL + 2, y * CELL + 2, CELL - 4, CELL - 4),
            border_radius=4,
        )


def reset_game():
    snake = [(COLS // 2, ROWS // 2),
             (COLS // 2 - 1, ROWS // 2),
             (COLS // 2 - 2, ROWS // 2)]
    direction = (1, 0)
    return snake, direction, direction, 0, new_fruit(snake)


def main():
    state = "menu"
    snake, direction, next_direction, score, fruit = reset_game()
    start_rect = pygame.Rect(WIDTH // 2 - 85, HEIGHT // 2 - 25, 170, 52)
    again_rect = pygame.Rect(WIDTH // 2 - 105, HEIGHT // 2 + 55, 210, 52)

    while True:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state == "menu" and start_rect.collidepoint(event.pos):
                    snake, direction, next_direction, score, fruit = reset_game()
                    state = "playing"
                elif state == "game_over" and again_rect.collidepoint(event.pos):
                    snake, direction, next_direction, score, fruit = reset_game()
                    state = "playing"

            if event.type == pygame.KEYDOWN and state == "playing":
                # جهت مخالف، در همان لحظه قابل انتخاب نیست.
                if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, 1):
                    next_direction = (0, -1)
                elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -1):
                    next_direction = (0, 1)
                elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (1, 0):
                    next_direction = (-1, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                    next_direction = (1, 0)

        screen.fill(BLACK)

        if state == "menu":
            draw_button("START", start_rect, mouse_pos)

        elif state == "playing":
            direction = next_direction
            head_x, head_y = snake[0]
            new_head = (head_x + direction[0], head_y + direction[1])

            # برخورد با دیواره یا بدن، پایان بازی را رقم می‌زند.
            hit_wall = not (0 <= new_head[0] < COLS and 0 <= new_head[1] < ROWS)
            eating = fruit is not None and new_head == fruit["position"]
            body_to_check = snake if eating else snake[:-1]
            hit_self = new_head in body_to_check

            if hit_wall or hit_self:
                state = "game_over"
            else:
                snake.insert(0, new_head)
                if eating:
                    score += fruit["points"]
                    fruit = new_fruit(snake)
                else:
                    snake.pop()

            if state == "playing":
                score_label = score_font.render(str(score), True, WHITE)
                screen.blit(score_label, (18, 14))
                draw_fruit(fruit)
                draw_snake(snake)

        elif state == "game_over":
            game_over_label = over_font.render("GAME OVER", True, RED)
            screen.blit(
                game_over_label,
                game_over_label.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 35)),
            )
            draw_button("START AGAIN", again_rect, mouse_pos)

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
