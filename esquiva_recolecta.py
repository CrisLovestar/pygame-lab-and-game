import random
import sys
import pygame


def main() -> None:
    pygame.init()
    width, height = 800, 600
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Esquiva y Recolecta - Minijuego Pygame")
    clock = pygame.time.Clock()

    font_hud = pygame.font.SysFont("arial", 22, bold=True)
    font_big = pygame.font.SysFont("arial", 42, bold=True)
    font_sub = pygame.font.SysFont("arial", 22)

    def reset_state():
        player_rect = pygame.Rect(width // 2 - 22, height - 70, 44, 44)
        orb_rect = pygame.Rect(random.randint(30, width - 54), random.randint(80, height - 140), 24, 24)
        hazards = []
        for _ in range(4):
            h = pygame.Rect(random.randint(20, width - 56), random.randint(-400, -40), 36, 36)
            hazards.append({"rect": h, "speed": random.uniform(170.0, 250.0)})
        return player_rect, orb_rect, hazards, 0, False

    player, orb, hazards, score, game_over = reset_state()
    player_speed = 380.0
    spawn_timer = 0.0

    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r and game_over:
                    player, orb, hazards, score, game_over = reset_state()
                    spawn_timer = 0.0

        if not game_over:
            keys = pygame.key.get_pressed()
            move_x = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
            move_y = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])

            if move_x != 0 and move_y != 0:
                move_x *= 0.70710678
                move_y *= 0.70710678

            player.x += int(move_x * player_speed * dt)
            player.y += int(move_y * player_speed * dt)
            player.clamp_ip(screen.get_rect())

            if player.colliderect(orb):
                score += 10
                orb.x = random.randint(25, width - orb.width - 25)
                orb.y = random.randint(70, height - orb.height - 90)

            difficulty_boost = min(220.0, score * 1.5)
            for item in hazards:
                h_rect = item["rect"]
                h_rect.y += int((item["speed"] + difficulty_boost) * dt)
                if h_rect.top > height:
                    h_rect.x = random.randint(15, width - h_rect.width - 15)
                    h_rect.y = random.randint(-120, -40)
                    item["speed"] = random.uniform(175.0, 270.0)

                if player.colliderect(h_rect):
                    game_over = True

            spawn_timer += dt
            if spawn_timer >= 4.0 and len(hazards) < 12:
                spawn_timer = 0.0
                new_h = pygame.Rect(random.randint(15, width - 51), random.randint(-100, -40), 36, 36)
                hazards.append({"rect": new_h, "speed": random.uniform(180.0, 260.0)})

        screen.fill((11, 15, 25))
        pygame.draw.rect(screen, (56, 189, 248), player, border_radius=8)
        pygame.draw.ellipse(screen, (52, 211, 153), orb)

        for item in hazards:
            pygame.draw.rect(screen, (244, 63, 94), item["rect"], border_radius=6)

        hud_text = font_hud.render(f"Puntuación: {score}   |   Obstáculos: {len(hazards)}", True, (241, 245, 249))
        screen.blit(hud_text, (16, 14))

        if game_over:
            over_surf = font_big.render("GAME OVER", True, (251, 113, 133))
            retry_surf = font_sub.render("Pulsa R para reiniciar o ESC para salir", True, (226, 232, 240))
            screen.blit(over_surf, over_surf.get_rect(center=(width // 2, height // 2 - 24)))
            screen.blit(retry_surf, retry_surf.get_rect(center=(width // 2, height // 2 + 26)))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
