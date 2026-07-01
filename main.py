import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
player_x, player_y = 400, 300
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: player_x -= 10
    if keys[pygame.K_RIGHT]: player_x += 10
    if keys[pygame.K_UP]: player_y -= 10
    if keys[pygame.K_DOWN]: player_y += 10
    
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255,0,0), (player_x, player_y, 50, 50))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
