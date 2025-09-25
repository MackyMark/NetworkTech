import sys
import pygame


def clamp_rect_to_screen(rect: pygame.Rect, screen_rect: pygame.Rect) -> None:
    rect.clamp_ip(screen_rect)


def handle_player_one_input(speed: int) -> tuple[int, int]:
    """Player 1 (J, L, I, K) -> left, right, up, down"""
    pressed = pygame.key.get_pressed()
    dx = 0
    dy = 0
    if pressed[pygame.K_j]:
        dx -= speed
    if pressed[pygame.K_l]:
        dx += speed
    if pressed[pygame.K_i]:
        dy -= speed
    if pressed[pygame.K_k]:
        dy += speed
    return dx, dy


def handle_player_two_input(speed: int) -> tuple[int, int]:
    """Player 2 (W, S, Left Arrow, Right Arrow) -> left, right, up, down"""
    pressed = pygame.key.get_pressed()
    dx = 0
    dy = 0
    if pressed[pygame.K_w]:
        dx -= speed
    if pressed[pygame.K_s]:
        dx += speed
    if pressed[pygame.K_LEFT]:
        dy -= speed
    if pressed[pygame.K_RIGHT]:
        dy += speed
    return dx, dy


def main() -> None:
    pygame.init()

    window_width, window_height = 1920, 1080
    background_color = (15, 17, 22)
    player_one_color = (255, 80, 80)  # red
    player_two_color = (80, 220, 120)  # green
    movement_speed_pixels_per_frame = 8

    screen = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption("Midterm-LabActivity #3 - Two Player Game")
    screen_rect = screen.get_rect()

    clock = pygame.time.Clock()

    # Player 1: circle (use rect for position and collision/bounds)
    p1_radius = 40
    p1_rect = pygame.Rect(0, 0, p1_radius * 2, p1_radius * 2)
    p1_rect.center = (screen_rect.width // 3, screen_rect.centery)

    # Player 2: rectangle
    p2_size = (90, 60)
    p2_rect = pygame.Rect(0, 0, *p2_size)
    p2_rect.center = (screen_rect.width * 2 // 3, screen_rect.centery)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Movement
        p1_dx, p1_dy = handle_player_one_input(movement_speed_pixels_per_frame)
        p2_dx, p2_dy = handle_player_two_input(movement_speed_pixels_per_frame)

        p1_rect.move_ip(p1_dx, p1_dy)
        p2_rect.move_ip(p2_dx, p2_dy)

        clamp_rect_to_screen(p1_rect, screen_rect)
        clamp_rect_to_screen(p2_rect, screen_rect)

        # Draw
        screen.fill(background_color)
        # Player 1 circle
        pygame.draw.ellipse(screen, player_one_color, p1_rect)
        # Player 2 rectangle
        pygame.draw.rect(screen, player_two_color, p2_rect)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()

