
import pygame

background_colour = (0, 0, 0)

level_width = 1200
level_height = 900
screen = pygame.display.set_mode((level_width, level_height))

homik = pygame.image.load("/home/bulia/Downloads/hamatro.jpg").convert()
pygame.display.set_caption('Ball')

x = 600
y = 800 
r = 100 #promień koła
acc = 0.3
velocity_x = 0
velocity_y = 0
g = 0.2
clock = pygame.time.Clock()
homik_SIZE = (216, 200)

# Scale the image to your needed size
homik = pygame.transform.scale(homik, homik_SIZE)


running = True

while running:
    screen.fill(background_colour)
    screen.blit(homik, (x - homik_SIZE[0] / 2, y - homik_SIZE[1] / 2))
    pygame.display.flip()
    pressed_keys = pygame.key.get_pressed()
    if pressed_keys[pygame.K_a]:
        velocity_x -= acc
    if pressed_keys[pygame.K_s]:
        velocity_y += acc
    if pressed_keys[pygame.K_d]:
        velocity_x += acc
    if pressed_keys[pygame.K_w]:
        velocity_y -= acc
    velocity_x *= 0.98
    velocity_y *= 0.995
    velocity_y += g
    if x < r or x > (level_width - r):
        velocity_x = -velocity_x * 1
    if y < r or y > (level_height - r):
        velocity_y = -velocity_y * 1  
    x += velocity_x
    y += velocity_y 
    clock.tick(60)
    for event in pygame.event.get():  
        if event.type == pygame.QUIT:
            running = False
 