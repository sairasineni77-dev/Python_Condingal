# ======================= SPACE INVADER =======================
# ⚠️ WARNINGS - READ BEFORE YOU RUN THE GAME
# ⚠️ 1. This game does NOT work in Google Colab. Colab has no game window or keyboard.
#       Run it in VS Code, IDLE or Terminal on your own computer.
# ⚠️ 2. Install pygame first:
#         Windows:  py -m pip install pygame
#         Mac:      python3 -m pip install pygame
# ⚠️ 3. Put these 5 images in the SAME folder as this .py file:
#         background.png, ufo.png, player.png, enemy.png, bullet.png
#       Otherwise you will get:  FileNotFoundError: No file 'background.png' found
# ⚠️ 4. Open that folder in VS Code (File > Open Folder) before pressing Run, so Python can find the images.
# ⚠️ 5. Click on the game window once so it receives your key presses.
# ⚠️ 6. Too fast or too slow? Change FPS, ENEMY_SPEED_X or PLAYER_SPEED in the settings below.
# HOW TO PLAY: Left/Right arrow keys = move, Space = shoot, close the window to quit.
# =============================================================

# math = distance for collisions, random = random enemy positions, pygame = the game library
import math
import random
import pygame

# ---------- settings (change these numbers to change the game) ----------
# frames per second: the game updates this many times each second, on every computer
FPS = 60
# how many pixels the player's ship moves each frame
PLAYER_SPEED = 5
# size of the game window in pixels
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
# where the player's ship starts
PLAYER_START_X = 370
PLAYER_START_Y = 380
# enemies start somewhere between these heights
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
# how fast enemies move sideways, and how far they drop when they hit a wall
ENEMY_SPEED_X = 2
ENEMY_SPEED_Y = 40
# how fast the bullet flies up
BULLET_SPEED_Y = 10
# a bullet hits an enemy when they are closer than this many pixels
COLLISION_DISTANCE = 27

# start pygame
pygame.init()
# the clock limits the game to FPS frames per second, so it is not too fast
clock = pygame.time.Clock()

# create the game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# load the background picture
background = pygame.image.load('background.png')

# window title and the small icon in the title bar
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

# ---------- player ----------
# the player's picture, starting position, and sideways speed (0 = not moving)
playerImg = pygame.image.load('player.png')
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerX_change = 0

# ---------- enemies (one list item per enemy) ----------
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
# how many enemies are on screen at once
num_of_enemies = 6

# create each enemy at a random place near the top
for _i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('enemy.png'))
    # 64 is the width of the enemy picture, so it never starts off the screen
    enemyX.append(random.randint(0, SCREEN_WIDTH - 64))
    enemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
    enemyX_change.append(ENEMY_SPEED_X)
    enemyY_change.append(ENEMY_SPEED_Y)

# ---------- bullet ----------
# "ready" = waiting in the ship (cannot be seen), "fire" = flying up the screen
bulletImg = pygame.image.load('bullet.png')
bulletX = 0
bulletY = PLAYER_START_Y
bulletX_change = 0
bulletY_change = BULLET_SPEED_Y
bullet_state = "ready"

# ---------- score ----------
score_value = 0
# None = pygame's built-in font (freesansbold), so no font file is needed
font = pygame.font.Font(None, 40)
# where the score is written (top-left corner)
textX = 10
textY = 10

# big font for the GAME OVER message
over_font = pygame.font.Font(None, 90)


# write the current score on the screen
def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))


# write GAME OVER in the middle of the screen
def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))


# draw the player's ship at (x, y)
def player(x, y):
    screen.blit(playerImg, (x, y))


# draw enemy number i at (x, y)
def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))


# fire the bullet: mark it as flying and draw it just above the middle of the ship
def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))


# True if the bullet is close enough to the enemy to count as a hit
def isCollision(enemyX, enemyY, bulletX, bulletY):
    # distance between two points (Pythagoras' theorem)
    distance = math.sqrt((enemyX - bulletX) ** 2 + (enemyY - bulletY) ** 2)
    return distance < COLLISION_DISTANCE


# ---------- game loop: runs many times per second until the window is closed ----------
running = True
while running:
    # wait so the game runs at FPS frames per second (stops it from running too fast)
    clock.tick(FPS)
    # clear the screen and draw the background
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    # check every key press and window event
    for event in pygame.event.get():
        # the window's close button stops the game
        if event.type == pygame.QUIT:
            running = False
        # a key was pressed down
        if event.type == pygame.KEYDOWN:
            # left arrow: move left
            if event.key == pygame.K_LEFT:
                playerX_change = -PLAYER_SPEED
            # right arrow: move right
            if event.key == pygame.K_RIGHT:
                playerX_change = PLAYER_SPEED
            # space: shoot, but only if no bullet is already flying
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                # the bullet starts where the ship is now
                bulletX = playerX
                fire_bullet(bulletX, bulletY)
        # an arrow key was let go: stop moving
        if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
            playerX_change = 0

    # ---------- player movement ----------
    playerX += playerX_change
    # keep the ship inside the screen (64 = width of the ship picture)
    playerX = max(0, min(playerX, SCREEN_WIDTH - 64))

    # ---------- enemy movement ----------
    for i in range(num_of_enemies):
        # GAME OVER: an enemy came down too low (close to the player)
        if enemyY[i] > 340:
            # move every enemy far off the screen so they disappear
            for j in range(num_of_enemies):
                enemyY[j] = 2000
            game_over_text()
            break

        # move the enemy sideways
        enemyX[i] += enemyX_change[i]
        # it hit the left or right wall: turn around and drop down one step
        if enemyX[i] <= 0 or enemyX[i] >= SCREEN_WIDTH - 64:
            enemyX_change[i] *= -1
            enemyY[i] += enemyY_change[i]

        # ---------- collision check ----------
        # the bullet hit this enemy
        if isCollision(enemyX[i], enemyY[i], bulletX, bulletY):
            # put the bullet back in the ship and add 1 point
            bulletY = PLAYER_START_Y
            bullet_state = "ready"
            score_value += 1
            # the enemy comes back at a new random place near the top
            enemyX[i] = random.randint(0, SCREEN_WIDTH - 64)
            enemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)

        # draw this enemy
        enemy(enemyX[i], enemyY[i], i)

    # ---------- bullet movement ----------
    # the bullet left the top of the screen: put it back in the ship
    if bulletY <= 0:
        bulletY = PLAYER_START_Y
        bullet_state = "ready"
    # the bullet is flying: draw it and move it up
    elif bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    # draw the player and the score, then show everything on the screen
    player(playerX, playerY)
    show_score(textX, textY)
    pygame.display.update()
