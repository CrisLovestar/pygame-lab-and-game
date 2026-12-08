import random
import sys
import pygame


def main() -> None:
    pygame.init()
    width, height = 800, 600
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("03 - Colisiones y Puntuación")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 24, bold=True)

    player = pygame.Rect(100, 100, 40, 40)
    coin = pygame.Rect(400, 300, 24, 24)
    score = 0
    speed = 340.0

    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        player.x += int(((keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])) * speed * dt)
        player.y += int(((keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])) * speed * dt)
        player.clamp_ip(screen.get_rect())

        if player.colliderect(coin):
            score += 1
            coin.x = random.randint(20, width - coin.width - 20)
            coin.y = random.randint(60, height - coin.height - 20)

        screen.fill((17, 24, 39))
        pygame.draw.rect(screen, (34, 197, 94), player, border_radius=6)
        pygame.draw.ellipse(screen, (245, 158, 11), coin)

        hud = font.render(f"Puntos: {score}", True, (243, 244, 246))
        screen.blit(hud, (16, 14))
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
