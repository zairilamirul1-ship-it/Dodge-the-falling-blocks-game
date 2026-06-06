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

    keys = pygame.key.get_pressed() #checking pressed keys
    if keys[pygame.K_LEFT] and player.x > 0: #move left
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.x < width - player_size: #move right
        player.x += player_speed       

    for block in blocks:
        if player.colliderect(block):
            game_over_text = pygame.font.SysFont(None, 100).render("Game Over", True, (255, 0, 0))
            screen.blit(game_over_text, (width // 2 - game_over_text.get_width() // 2, height // 2 - game_over_text.get_height() // 2))
            running = False
    # print("this is player.x location")
    # print(player.x)
    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()

