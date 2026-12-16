import pygame

pygame.init()

WIDTH, HEIGHT = 600, 400
WHITE = (255, 255, 255)
BLUE = (0, 102, 255)
RED = (255, 51, 51)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Add Sprites Project")

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, x, y):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def move_right(self, pixels):
        self.rect.x += pixels

    def move_left(self, pixels):
        self.rect.x -= pixels

    def move_up(self, pixels):
        self.rect.y -= pixels

    def move_down(self, pixels):
        self.rect.y += pixels

player_sprite = Sprite(BLUE, 50, 50, 100, 150)
static_sprite = Sprite(RED, 50, 50, 400, 150)

all_sprites = pygame.sprite.Group()
all_sprites.add(player_sprite)
all_sprites.add(static_sprite)

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_sprite.move_left(5)
    if keys[pygame.K_RIGHT]:
        player_sprite.move_right(5)
    if keys[pygame.K_UP]:
        player_sprite.move_up(5)
    if keys[pygame.K_DOWN]:
        player_sprite.move_down(5)

    player_sprite.rect.clamp_ip(screen.get_rect())

    screen.fill(WHITE)
    all_sprites.draw(screen)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
