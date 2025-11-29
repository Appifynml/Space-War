import pygame
import os
from pygame import mixer
pygame.init()
mixer.init()

WIDTH, HEIGHT = 1000, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space War")

lost = False
SPACESHIP_VEL = 1
WHITE = (255, 255, 255)
BLACK = pygame.Color("#040404")
RED_COLOR = pygame.Color("#FF0303")
YELLOW_COLOR = pygame.Color("#FFFF03")

SPACESHIP_WIDTH, SPACESHIP_HEIGHT = (60, 50)

YELLOW = pygame.transform.scale(pygame.image.load(os.path.join("img\\spaceship_yellow.png")), (SPACESHIP_WIDTH, SPACESHIP_HEIGHT))
RED = pygame.transform.scale(pygame.image.load(os.path.join("img\\spaceship_red.png")), (SPACESHIP_WIDTH, SPACESHIP_HEIGHT))
BG = pygame.transform.scale(pygame.image.load(os.path.join("img\\space.png")), (WIDTH, HEIGHT))

#Rotated Images
RED = pygame.transform.rotate(RED, (90))
YELLOW = pygame.transform.rotate(YELLOW, (-90))

def collide_sound():
    mixer.music.load("img\\Gun+Silencer.mp3")
    mixer.music.set_volume(0.5)
    mixer.music.play(1)

def shoot_sound():
    mixer.music.load("img\\Grenade+1.mp3")
    mixer.music.set_volume(0.5)
    mixer.music.play(1)
    
def draw(red, yellow, red_lasers, yellow_lasers):    
    WIN.blit(RED, (red.x, red.y))
    WIN.blit(YELLOW, (yellow.x, yellow.y))

    for bullet in red_lasers:
        pygame.draw.rect(WIN, RED_COLOR, bullet)
    for bullet in yellow_lasers:
        pygame.draw.rect(WIN, YELLOW_COLOR, bullet)

def red_control(red, border):
    key_pressed = pygame.key.get_pressed()
    if key_pressed[pygame.K_RIGHT] and red.x <= border.x - SPACESHIP_WIDTH + 10:
        red.x += SPACESHIP_VEL
    if key_pressed[pygame.K_LEFT] and red.x >= 0:
        red.x -= SPACESHIP_VEL
    if key_pressed[pygame.K_UP] and red.y >= 0:
        red.y -= SPACESHIP_VEL
    if key_pressed[pygame.K_DOWN] and red.y <= HEIGHT - SPACESHIP_WIDTH:
        red.y += SPACESHIP_VEL

def yellow_control(yellow, border):
    key_pressed = pygame.key.get_pressed()
    if key_pressed[pygame.K_s] and yellow.x <= WIDTH - SPACESHIP_WIDTH + 7:
        yellow.x += SPACESHIP_VEL
    if key_pressed[pygame.K_a] and yellow.x >= border.x - SPACESHIP_WIDTH + 67:
        yellow.x -= SPACESHIP_VEL
    if key_pressed[pygame.K_w] and yellow.y >= 0:
        yellow.y -= SPACESHIP_VEL
    if key_pressed[pygame.K_z] and yellow.y <= HEIGHT - SPACESHIP_WIDTH:
        yellow.y += SPACESHIP_VEL

def yellow_handle_bullet(red, yellow_lasers):
    for bullet in yellow_lasers:
        bullet.x -= 5
        if red.colliderect(bullet):
            yellow_lasers.remove(bullet)
            collide_sound()
            return True
    return False

def red_handle_bullet(red_lasers, yellow):
    for bullet in red_lasers:
        bullet.x += 5
        if yellow.colliderect(bullet):
            red_lasers.remove
            (bullet)
            collide_sound()
            return True
    return False

def main():
    global lost
    run = True
    RED_LIVES = 5
    red_lasers = []
    YELLOW_LIVES = 5
    yellow_lasers = []
    main_font = pygame.font.SysFont("comicsansms", 40, bold= True, italic= True)        
    lost_font = pygame.font.SysFont("comicsansms", 150, bold= True, italic= True)
    _lost_font = pygame.font.SysFont("comicsansms", 90, bold= True, italic= True)
    red = pygame.Rect(20, HEIGHT/2 - RED.get_height(), SPACESHIP_WIDTH, SPACESHIP_HEIGHT)
    yellow = pygame.Rect(WIDTH - 70, HEIGHT/2 - YELLOW.get_height(), SPACESHIP_WIDTH, SPACESHIP_HEIGHT)

    while run:
        WIN.blit(BG, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if lost != True:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RCTRL:
                        bullet = pygame.Rect(red.x + red.width, red.y + red.height - 20, 10, 5)
                        red_lasers.append(bullet)
                        shoot_sound()

                    if event.key == pygame.K_LCTRL:
                        bullet = pygame.Rect(yellow.x, yellow.y + yellow.height - 20, 10, 5)
                        yellow_lasers.append(bullet)
                        shoot_sound()

        red_lives = main_font.render(f"LIVES: {RED_LIVES}", True, WHITE)
        yellow_lives = main_font.render(f"LIVES: {YELLOW_LIVES}", True, WHITE)

        WIN.blit(red_lives, (10, 10))
        WIN.blit(yellow_lives, (WIDTH - yellow_lives.get_width() - 10, 10))
        
        if lost != True:
            if yellow_handle_bullet(red, yellow_lasers):
                RED_LIVES -= 1

            if red_handle_bullet(red_lasers, yellow):
                YELLOW_LIVES -= 1

        
        BORDER = pygame.draw.line(WIN, (BLACK), (WIDTH/2, 0), (WIDTH/2, HEIGHT), 7)

        if lost != True:
            red_control(red, BORDER)
            yellow_control(yellow, BORDER)

        draw(red, yellow, red_lasers, yellow_lasers)
        
        if RED_LIVES <= 0:
            __lost_font = _lost_font.render("YELLOW WINS!", True, (WHITE))
            WIN.blit(__lost_font, (WIDTH/2 - 350, HEIGHT/2 - 100))
            lost = True

        if YELLOW_LIVES <= 0:
            ___lost_font = lost_font.render("RED WINS!", True, (WHITE))
            WIN.blit(___lost_font, (WIDTH/2 - 450, HEIGHT/2 - 100))
            lost = True

        pygame.display.update()

if __name__ == "__main__":
    main()