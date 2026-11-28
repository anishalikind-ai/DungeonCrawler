import pygame

# Create the game window. set_mode((width,height))
window = pygame.display.set_mode((600,600))

# load images
player_image = pygame.image.load("Player.png")
background_image = pygame.image.load("Background.png")

# resize
player_image = pygame.transform.scale(player_image,(80,90))
background_image = pygame.transform.scale(background_image,(600,600))

# create rectangle
player_rect = player_image.get_rect()
player_rect.x = 300
player_rect.y = 425

# create gameloop
running = True

while running:
    window.fill("red")
    window.blit(background_image,(0,0))
    window.blit(player_image,player_rect)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    key = pygame.key.get_pressed()
    if key[pygame.K_RIGHT]:
        player_rect.x += 5
    if key[pygame.K_LEFT]:
        player_rect.x -= 5
    pygame.display.update()

pygame.quit()