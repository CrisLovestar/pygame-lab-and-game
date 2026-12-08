import array
import math
import sys
import pygame


def build_beep_sound(freq_hz: float = 520.0, duration_s: float = 0.12, sample_rate: int = 22050) -> pygame.mixer.Sound:
    n_samples = int(sample_rate * duration_s)
    samples = array.array("h")
    amplitude = 9000
    for i in range(n_samples):
        t = i / sample_rate
        envelope = max(0.0, 1.0 - (i / n_samples))
        val = int(amplitude * envelope * math.sin(2.0 * math.pi * freq_hz * t))
        samples.append(val)
    return pygame.mixer.Sound(buffer=samples.tobytes())


def main() -> None:
    pygame.init()
    pygame.mixer.init(frequency=22050, size=-16, channels=1)
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("04 - Audio Sintético y Figuras")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 20)

    beep = build_beep_sound()

    running = True
    while running:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                beep.play()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                beep.play()

        screen.fill((24, 24, 27))
        pygame.draw.circle(screen, (239, 68, 68), (220, 300), 65)
        pygame.draw.rect(screen, (59, 130, 246), (340, 235, 130, 130), width=4, border_radius=12)
        pygame.draw.polygon(screen, (16, 185, 129), [(580, 230), (520, 360), (640, 360)])

        info = font.render("Pulsa ESPACIO o haz clic para reproducir un efecto de sonido", True, (228, 228, 231))
        screen.blit(info, (20, 20))
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
