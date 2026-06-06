# Example file showing a basic pygame "game loop"

import pygame
# pygame setup
pygame.init()

width, height = 1280, 720

screen = pygame.display.set_mode((width, height)) #screen size
clock = pygame.time.Clock() #
running = True

player_size =30
player = pygame.Rect(width // 2, height // 2, player_size, player_size) #x, y, width, height

enemy_size = 30
enemy = pygame.Rect(20, 20, enemy_size, enemy_size) #x, y, width, height

bullet_size = 10

weapon = pygame.Rect(1000, 20, 30, 10) #x, y, width, height

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill((255, 255, 255)) #white background
    pygame.draw.rect(screen, ((0, 0, 0)), player) #draw the player as a green square
    pygame.draw.rect(screen, ((255, 0, 0)), enemy) #draw the enemy as a red square
    pygame.draw.rect(screen, ((128, 128, 128)), weapon) #draw the weapon as a blue square
    
    movement = 5
    keys = pygame.key.get_pressed() #checking pressed keys
    if keys[pygame.K_LEFT]: #move left
        player.x -= movement
    if keys[pygame.K_RIGHT]: #move right
        player.x += movement       
    """""
    if keys[pygame.K_UP]: #move up
            player.y -= movement
    if keys[pygame.K_DOWN]: #move down
            player.y += movement """""
    
    if player.x < 0: #keep player on the screen
        player.x = 0
    """if player.x > width - player.width:
        player.x = width - player.width
    if player.y < 0: #keep player on the screen
        player.y = 0
    if player.y > height - player.height:
        player.y = height - player.height
    """
    enemy_movement = 1
    if player.x < enemy.x: #move enemy left
        enemy.x -= enemy_movement
    if player.x > enemy.x: #move enemy right
        enemy.x += enemy_movement
    if player.y < enemy.y: #move enemy up
        enemy.y -= enemy_movement
    if player.y > enemy.y: #move enemy down
        enemy.y += enemy_movement

    if player.colliderect(weapon): #check for collision with weapon
        weapon.x = player.x + 4
        weapon.y = player.y + 4
        bullet = pygame.Rect(weapon.x + weapon.width, weapon.y + weapon.height // 2 - bullet_size // 2, bullet_size, bullet_size) #x, y, width, height
        pygame.draw.rect(screen, ((0, 0, 255)), bullet) #draw the bullet as a blue square
        if bullet.colliderect(enemy): #check for collision with enemy
            enemy.x = 20
            enemy.y = 20
            enemy_dissapear = True
        
        
    if player.colliderect(enemy): #check for collision
        screen.fill((255, 255, 255)) #white background
        font = pygame.font.Font(None, 74)
        text = font.render("Game Over!", True, (0, 0, 0))
        screen.blit(text, (width // 2 - text.get_width() // 2, height // 2 - text.get_height() // 2))
        delay = 5000 #delay for 2 seconds
        running = False
        
    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
