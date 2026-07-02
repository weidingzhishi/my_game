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
    

    screen.fill((50, 50, 50))  # 玩家B改成灰色背景
    font = pygame.font.Font("msyh.ttc", 36)
    text = font.render("合作游戏", True, (255,255,255))
    screen.blit(text, (10, 10)) # 玩家B加上标题

    pygame.draw.rect(screen, (255,0,0), (player_x, player_y, 50, 50))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
