# Example file showing a basic pygame "game loop"

import pygame
import random
# pygame setup
pygame.init()

width, height = 1280, 720

screen = pygame.display.set_mode((width, height)) #screen size
clock = pygame.time.Clock() #
running = True

player_size =50
player_speed = 15
player = pygame.Rect(width // 2, 650, player_size, player_size) #x, y, width, height

block_size = 70
block_speed = 5 #x, y, width, height
blocks = [pygame.Rect(random.randint(0, width - block_size), 0, block_size, block_size)]
block_spawn_count = 0

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill((255, 255, 255)) #white background
    pygame.draw.rect(screen, (0, 0, 0), player) #draw the player as a black square

    for block in blocks:
        block.y += block_speed
        if block.y > height:
            block.x = random.randint(0, width - block_size)
            block.y = 0
        pygame.draw.rect(screen, (255, 0, 0), block) #draw the enemy as a red square
        block_speed += 1

        
    keys = pygame.key.get_pressed() #checking pressed keys
    if keys[pygame.K_LEFT] and player.x > 0: #move left
        player.x -= 5
    if keys[pygame.K_RIGHT] and player.x < 1230: #move right
        player.x += 5       

    
    # print("this is player.x location")
    # print(player.x)
    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()

