import pygame

pygame.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("My first game screen")

BG_COLOR = (255, 255, 255)
RECT_COLOR = (0, 128, 255)
TEXT_COLOR = (0, 0, 0)

rect_box = pygame.Rect(0, 0, 200, 100)
rect_box.center = (320, 240)

font = pygame.font.Font(None, 36)
text_surface = font.render("Hello Pygame!", True, TEXT_COLOR)
text_rect = text_surface.get_rect(center=(320, 150))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BG_COLOR)
    pygame.draw.rect(screen, RECT_COLOR, rect_box)
    screen.blit(text_surface, text_rect)
    pygame.display.flip()

pygame.quit()
