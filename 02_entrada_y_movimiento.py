import sys
import pygame


def main() -> None:
    pygame.init()
    width, height = 800, 600
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("02 - Entrada de Teclado y Ratón")
    clock = pygame.time.Clock()

    player = pygame.Rect(380, 280, 44, 44)
    speed = 320.0  # píxeles por segundo
    pos_x, pos_y = float(player.x), float(player.y)
    color = (56, 189, 248)

    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Teletransporta el jugador al clic izquierdo
                pos_x = event.pos[0] - player.width / 2
                pos_y = event.pos[1] - player.height / 2
                color = (250, 204, 21) if color != (250, 204, 21) else (56, 189, 248)

        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT])
        dy = (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP])

        # Normaliza diagonal para evitar mayor velocidad en diagonal
        if dx != 0 and dy != 0:
            inv_sqrt2 = 0.70710678
            dx *= inv_sqrt2
            dy *= inv_sqrt2

        pos_x += dx * speed * dt
        pos_y += dy * speed * dt
        player.topleft = (round(pos_x), round(pos_y))
        player.clamp_ip(screen.get_rect())
        pos_x, pos_y = float(player.x), float(player.y)

        screen.fill((15, 23, 42))
        pygame.draw.rect(screen, color, player, border_radius=8)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
