# pygame-lab-and-gameRepositorio con ejemplos modulares en Python usando **Pygame** para ilustrar conceptos clave de desarrollo de juegos 2D y un minijuego arcade jugable.

## Requisitos e instalación

1. Clona el repositorio y entra en la carpeta:
   ```bash
   git clone https://github.com/<tu-usuario>/pygame-lab-and-game.git
   cd pygame-lab-and-game
   ```
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Contenido del repositorio

### Ejemplos de funcionalidades (`examples/`)

* **`examples/01_ventana_y_bucle.py`**
  * **Qué hace:** Inicializa Pygame, abre una ventana de `800x600`, fija un límite de `60 FPS` con `pygame.time.Clock` y gestiona eventos de cierre (`QUIT` y tecla `ESC`).
  * **Conceptos clave:** Bucle principal del juego (`game loop`), `delta time` (`dt`) y limpieza de recursos con `pygame.quit()`.

* **`examples/02_entrada_y_movimiento.py`**
  * **Qué hace:** Permite mover un bloque con `WASD` o las flechas direccionales, normaliza el movimiento diagonal, restringe la posición dentro de la pantalla y reposiciona/cambia el color al hacer clic izquierdo.
  * **Conceptos clave:** `pygame.key.get_pressed()`, `pygame.MOUSEBUTTONDOWN`, `pygame.Rect.clamp_ip()` y movimiento independiente de la tasa de fotogramas.

* **`examples/03_colisiones_y_puntuacion.py`**
  * **Qué hace:** Controla un jugador que recoge monedas en posiciones aleatorias, incrementa un contador de puntos y muestra el marcador en pantalla.
  * **Conceptos clave:** `pygame.Rect.colliderect()`, generación aleatoria con `random` y renderizado de texto con `pygame.font.SysFont()`.

* **`examples/04_audio_y_formas.py`**
  * **Qué hace:** Dibuja círculo, rectángulo y triángulo en pantalla y reproduce un efecto sonoro generado matemáticamente en memoria al pulsar `ESPACIO` o hacer clic.
  * **Conceptos clave:** `pygame.draw`, `pygame.mixer` y síntesis de ondas PCM con `array` y `math.sin`.

### Videojuego (`game/`)

* **`game/esquiva_recolecta.py`**
  * **Qué hace:** Minijuego arcade en el que mueves el bloque azul (`WASD` o flechas) para recolectar núcleos verdes (`+10` puntos) mientras esquivas bloques rojos que caen. Cada 4 segundos se añade un obstáculo adicional (hasta 12) y la velocidad sube conforme aumenta la puntuación. Incluye pantalla de *Game Over* y reinicio inmediato con `R`.
  * **Conceptos clave:** Integración de bucle de juego, dificultad progresiva, detección de colisiones múltiples y gestión de estados (`jugando` / `game_over`).

## Cómo ejecutar los scripts

```bash
python examples/01_ventana_y_bucle.py
python examples/02_entrada_y_movimiento.py
python examples/03_colisiones_y_puntuacion.py
python examples/04_audio_y_formas.py
python game/esquiva_recolecta.py
```
