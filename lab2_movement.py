import sys
import pygame


def clamp_rect_to_screen(rect: pygame.Rect, screen_rect: pygame.Rect) -> None:
    """Clamp a rect so it never leaves the screen bounds (in-place)."""
    rect.clamp_ip(screen_rect)


def main() -> None:
    pygame.init()

    window_width, window_height = 800, 600
    background_color = (18, 18, 24)
    static_shape_color = (50, 150, 255)
    text_color = (240, 240, 240)
    movement_speed_pixels_per_frame = 5

    screen = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption("Midterm-LabActivity #2 - Movement (Text)")
    screen_rect = screen.get_rect()

    clock = pygame.time.Clock()

    # Prepare text to move
    font = pygame.font.Font(None, 64)
    text_surface = font.render("Move Me", True, text_color)
    text_rect = text_surface.get_rect(center=screen_rect.center)

    # Create a static shape in the center (a rectangle)
    shape_width, shape_height = 160, 100
    static_shape_rect = pygame.Rect(0, 0, shape_width, shape_height)
    static_shape_rect.center = screen_rect.center

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pressed = pygame.key.get_pressed()

        # Required key mapping:
        # - W: move LEFT
        # - S: move RIGHT
        # - Left Arrow: move UP
        # - Right Arrow: move DOWN
        dx = 0
        dy = 0
        if pressed[pygame.K_w]:
            dx -= movement_speed_pixels_per_frame
        if pressed[pygame.K_s]:
            dx += movement_speed_pixels_per_frame
        if pressed[pygame.K_LEFT]:
            dy -= movement_speed_pixels_per_frame
        if pressed[pygame.K_RIGHT]:
            dy += movement_speed_pixels_per_frame

        text_rect.move_ip(dx, dy)
        clamp_rect_to_screen(text_rect, screen_rect)

        screen.fill(background_color)
        pygame.draw.rect(screen, static_shape_color, static_shape_rect)
        screen.blit(text_surface, text_rect)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()

