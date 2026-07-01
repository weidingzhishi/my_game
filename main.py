import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
# 玩家坐标
player_x, player_y = 400, 300
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # 临时移动逻辑（用方向键）
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: player_x -= 5
    if keys[pygame.K_RIGHT]: player_x += 5
    
    screen.fill((0, 0, 0))          # 背景（玩家B待会要改这里）
    pygame.draw.rect(screen, (255,0,0), (player_x, player_y, 50, 50))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
