import  pygame

pygame.init()

WIDTH = 800
HEIGHT = 600



SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('кто читает тот лох')

running = True
while running:

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    SCREEN.fill('blue')
    pygame.display.update()

pygame.quit()

