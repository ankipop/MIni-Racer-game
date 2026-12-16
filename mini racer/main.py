import random
import sys
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Racer")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Player car (blue)
player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 70, 50, 30)
player_speed = 6

# Enemy cars (red)
cars = [[random.randint(50, 700), random.randint(-300, -50)] for _ in range(3)]
speed = 5
score = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Steer player left/right
    keys = pygame.key.get_pressed()
    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player.left > 0:
        player.x -= player_speed
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player.right < WIDTH:
        player.x += player_speed

    screen.fill((15, 15, 25))

    # Draw player
    pygame.draw.rect(screen, (60, 180, 255), player, border_radius=5)

    # Move and draw enemy cars
    for car in cars:
        enemy_rect = pygame.Rect(car[0], car[1], 50, 30)
        pygame.draw.rect(screen, "red", enemy_rect, border_radius=5)

        car[1] += speed
        if car[1] > HEIGHT:
            car[0] = random.randint(50, 700)
            car[1] = random.randint(-150, -30)
            score += 1
            speed += 0.15  # gradually speed up

        if player.colliderect(enemy_rect):
            print("Crash! Final Score:", score)
            running = False
            break

    score_surf = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_surf, (15, 15))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()