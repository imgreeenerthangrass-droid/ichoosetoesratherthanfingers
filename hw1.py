import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Custom Event: Sprite Color Changer")

CHANGE_COLOR = pygame.USEREVENT + 1


pygame.time.set_timer(CHANGE_COLOR, 2000)

class ColoredSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.width = width
        self.height = height
        self.image = pygame.Surface([width, height])
        self.change_color() # Assign initial random color
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def change_color(self):
        """Generates a random RGB color and fills the sprite surface."""
        random_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.image.fill(random_color)

sprite1 = ColoredSprite(200, 200, 150, 150)
sprite2 = ColoredSprite(450, 200, 150, 150)

all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1)
all_sprites.add(sprite2)

clock = pygame.time.Clock()
running = True

while running:
    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_COLOR:
            for sprite in all_sprites:
                sprite.change_color()

    screen.fill((30, 30, 30)) 
    all_sprites.draw(screen)  
    
    pygame.display.flip()     
    clock.tick(FPS)           

pygame.quit()