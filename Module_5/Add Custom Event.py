import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
WHITE = (255, 255, 255)
BLUE = (0, 102, 255)
RED = (255, 51, 51)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Add Custom Event")

CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 500)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, x, y):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def change_color(self):
        new_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.image.fill(new_color)

sprite1 = Sprite(BLUE, 60, 60, 150, 170)
sprite2 = Sprite(RED, 60, 60, 390, 170)

all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1)
all_sprites.add(sprite2)

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_COLOR:
            sprite1.change_color()
            sprite2.change_color()

    screen.fill(WHITE)
    all_sprites.draw(screen)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
