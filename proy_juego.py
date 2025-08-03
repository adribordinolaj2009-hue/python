import pygame
import random

# Inicializar Pygame
pygame.init()

# Pantalla
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Avión Disparando (con clic)")

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Cargar imágenes
background = pygame.image.load("imagen.png")
player_img = pygame.image.load("avion.png")
player_img = pygame.transform.scale(player_img, (60, 40))

# Jugador
player_width = 50
player_height = 40
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - player_height - 10
player_speed = 6

# Balas
bullets = []
bullet_speed = 7

# Enemigos
enemies = []
enemy_width = 40
enemy_height = 30
enemy_speed = 3
spawn_delay = 30
frame_count = 0

# Fuente y score
font = pygame.font.SysFont(None, 30)
score = 0
clock = pygame.time.Clock()
running = True
game_over = False

# Función para reiniciar variables del juego
def reiniciar_juego():
    global bullets, enemies, player_x, score, frame_count, game_over
    bullets = []
    enemies = []
    player_x = WIDTH // 2 - player_width // 2
    score = 0
    frame_count = 0
    game_over = False

# Bucle principal
while running:
    clock.tick(60)
    screen.blit(background, (0, 0))

    # Manejo de eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
          
        # Si el juego se acabo   
        if game_over and event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()  # Obtener posición del clic
            if button_rect.collidepoint(mouse_pos):  # Si clic dentro del botón
                reiniciar_juego()  # Reinicia el juego           
            
    if not game_over and event.type == pygame.MOUSEBUTTONDOWN:
            bullets.append([player_x + player_width // 2, player_y])

    if not game_over:
        # Movimiento del jugador
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
            player_x += player_speed

        # Movimiento de balas
        for bullet in bullets[:]:
            bullet[1] -= bullet_speed
            if bullet[1] < 0:
                bullets.remove(bullet)

        # Crear enemigos
        if frame_count % spawn_delay == 0:
            enemy_x = random.randint(0, WIDTH - enemy_width)
            enemies.append([enemy_x, 0])

        # Mover enemigos
        for enemy in enemies[:]:
            enemy[1] += enemy_speed
            if enemy[1] > HEIGHT:
                enemies.remove(enemy)

        # Colisiones bala-enemigo
        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if enemy[0] < bullet[0] < enemy[0] + enemy_width and \
                   enemy[1] < bullet[1] < enemy[1] + enemy_height:
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    score += 1
                    break

        # Colisión jugador-enemigo
        for enemy in enemies:
            if (enemy[0] < player_x + player_width and enemy[0] + enemy_width > player_x and
                enemy[1] < player_y + player_height and enemy[1] + enemy_height > player_y):
                game_over = True

        # Dibujar jugador
        screen.blit(player_img, (player_x, player_y))

        # Dibujar balas
        for bullet in bullets:
            pygame.draw.circle(screen, RED, bullet, 5)

        # Dibujar enemigos
        for enemy in enemies:
            pygame.draw.rect(screen, BLACK, (enemy[0], enemy[1], enemy_width, enemy_height))

        # Mostrar puntaje
        score_text = font.render(f"Puntos: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))

        frame_count += 1

    else:
    # Pantalla de fin de juego
        game_over_text = font.render("Juego terminado", True, RED)
        final_score = font.render(f"Puntaje final: {score}", True, BLACK)
        restart_text = font.render("Reinicio", True, BLACK)
        screen.blit(game_over_text, (WIDTH // 2 - 80, HEIGHT // 2 - 20))
        screen.blit(final_score, (WIDTH // 2 - 80, HEIGHT // 2 - 10))

    # Dibuja botón de reinicio (rectángulo azul con texto)
        button_rect = pygame.Rect(WIDTH // 2 - 50, HEIGHT // 2 + 30, 100, 30)
        pygame.draw.rect(screen, (0, 120, 255), button_rect)
        screen.blit(restart_text, (WIDTH // 2 - 30, HEIGHT // 2 + 35))

    pygame.display.flip()
    frame_count+=1
    
pygame.quit()
