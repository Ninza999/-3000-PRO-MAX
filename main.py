import pygame
import random

pygame.init()


WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("укенгшщ")

clock = pygame.time.Clock()


WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)


player = pygame.Rect(375, 500, 50, 50)
player_speed = 5


bullets = []
bullet_speed = 7


enemies = []
enemy_speed = 3
enemy_spawn_timer = 0

running = True
while running:
    clock.tick(60)
    SCREEN.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet = pygame.Rect(player.centerx - 5, player.top, 10, 20)
                bullets.append(bullet)


    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_d] and player.right < WIDTH:
        player.x += player_speed
    if keys[pygame.K_w] and player.top > 0:
        player.y -= player_speed
    if keys[pygame.K_s] and player.bottom < HEIGHT:
        player.y += player_speed


    for bullet in bullets[:]:
        bullet.y -= bullet_speed
        if bullet.bottom < 0:
            bullets.remove(bullet)


    enemy_spawn_timer += 1
    if enemy_spawn_timer > 60:
        enemy = pygame.Rect(random.randint(0, WIDTH - 40), 0, 40, 40)
        enemies.append(enemy)
        enemy_spawn_timer = 0


    for enemy in enemies[:]:
        enemy.y += enemy_speed
        if enemy.top > HEIGHT:
            enemies.remove(enemy)


    for enemy in enemies[:]:
        for bullet in bullets[:]:
            if enemy.colliderect(bullet):
                enemies.remove(enemy)
                bullets.remove(bullet)
                break



    pygame.draw.rect(SCREEN, BLUE, player)

    for bullet in bullets:
        pygame.draw.rect(SCREEN, WHITE, bullet)

    for enemy in enemies:
        pygame.draw.rect(SCREEN, RED, enemy)

    pygame.display.update()

pygame.quit()