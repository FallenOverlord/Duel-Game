import pygame
import os
from math import sqrt

pygame.init()


#sound
pygame.mixer.init()
BULLET_FIRE_SOUND = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'Gun+Silencer.mp3'))
BULLET_HIT_SOUND= pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'Grenade+1.mp3'))
#BO_WINS_SOUND = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'Bowins.mp3'))
#CAI_WINS_SOUND = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'caiwins.mp3'))
WIN_SOUND = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'win.wav'))
BGM = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'caivshong_bgm.wav'))
#BGM.play()
HEALING = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'heal.wav'))
TURBO = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'turbo.mp3'))
STRIKE = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'bo_strike.wav'))
SUPPRESION = pygame.mixer.Sound(os.path.join('pygame','duel', 'Assets', 'suppresion.wav'))

#font
pygame.font.init()
HP_FONT = pygame.font.SysFont('comicsans', 8)
WINNER_FONT = pygame.font.SysFont(os.path.join('pygame','duel', 'Assets', 'chinese.msyh.ttf'), 80)
WARNING_FONT = pygame.font.SysFont('Trebuchet MS', 10)

#const in capitals!
#main surfacce_create(1st step)
WIDTH, HEIGHT = 900, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("洪博 VS 蔡总！")

#colors collection in RGB
PINK = 220, 105, 225
BLACK = 0, 0, 0
RED = 255, 0, 0
YELLOW = 0, 255, 0
WHITE = 255, 255, 255
BLOOD = 220, 0, 0
PURPLE = 153, 51, 255
GOLD = 255, 255, 0

FPS = 60

YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT +2

SHIP_WIDTH, SHIP_HEIGHT = 60, 60

yellow_score= 0
red_score = 0


#import characters and rotate & resize
YELLOW_SPACESHIP_IMAGE = pygame.image.load(os.path.join('pygame','duel', 'Assets', 'bo.png'))
YELLOW_SPACESHIP = pygame.transform.rotate( pygame.transform.scale(YELLOW_SPACESHIP_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

RED_SPACESHIP_IMAGE = pygame.image.load(os.path.join('pygame','duel', 'Assets', 'cai.jpg'))
RED_SPACESHIP = pygame.transform.rotate( pygame.transform.scale(RED_SPACESHIP_IMAGE, (SHIP_WIDTH, SHIP_HEIGHT)), 0)

SPACE_BACKGROUND = pygame.transform.scale( pygame.image.load(os.path.join('pygame','duel', 'Assets', 'space.png')), (WIDTH, HEIGHT) )

#fill the screen with RGB collors
#update the display
def draw_window(red, yellow, red_bullets, yellow_bullets, red_hp, yellow_hp, red_ability_charge, yellow_ability_charge):
    #backgroundS 
    WIN.blit(SPACE_BACKGROUND, (0, 0)   )

    #ability charge
    pygame.draw.rect(WIN, GOLD,(red.x - 20, red.y - 10, red_ability_charge, 3))
    pygame.draw.rect(WIN, GOLD,(yellow.x - 20, yellow.y - 10, yellow_ability_charge, 3))

    #health bar(inner)
    pygame.draw.rect(WIN, BLOOD,(red.x - 20, red.y - 20, red_hp*10,10))
    pygame.draw.rect(WIN, BLOOD,(yellow.x - 20, yellow.y - 20, yellow_hp*10,10))
    #health bar(outer)
    pygame.draw.rect(WIN, WHITE,(red.x - 20, red.y - 20, 100,10),1)
    pygame.draw.rect(WIN, WHITE,(yellow.x - 20, yellow.y - 20, 100,10),1)
    #HP info
    red_hp_text = HP_FONT.render(str(red_hp), 1, WHITE)
    yellow_hp_text = HP_FONT.render(str(yellow_hp), 1, WHITE)
    WIN.blit(red_hp_text, (red.x + 30, red.y -22))
    WIN.blit(yellow_hp_text, (yellow.x + 30, yellow.y - 22))

    #characters
    WIN.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))
    WIN.blit(RED_SPACESHIP, (red.x, red.y))

    #bullets
    for bullet in red_bullets:
        pygame.draw.rect(WIN, RED, bullet)

    for bullet in yellow_bullets:
        pygame.draw.rect(WIN, YELLOW, bullet)

    pygame.display.update()

def draw_winner(red_hp, yellow_hp, winner_text, red_score, yellow_score, red_list, yellow_list):
    #deterine who wins

    if red_hp <= 0:
        winner_text = "Hong Bo Wins!"
        yellow_score += 1
        #BO_WINS_SOUND.play()
    if yellow_hp <= 0:
        winner_text = "Cai Zong Wins!"
        red_score += 1
    #CAI_WINS_SOUND.play()
    if winner_text != '':
        red_list = []
        yellow_list = []
        WIN_SOUND.play()
        draw_text = WINNER_FONT.render(winner_text, 1, WHITE)
        WIN.blit(draw_text, (WIDTH/2 - draw_text.get_width()/2, HEIGHT/2 -draw_text.get_height()/2))    
        score_text = WINNER_FONT.render((str(red_score) + " : "+ str(yellow_score)), 1, PINK)
        WIN.blit(score_text, (400, 400))
        pygame.display.update()
        pygame.time.delay(5000)

        main()
        #return red_score, yellow_score


def warning_sign(warning_text, player):
    draw_sign = WARNING_FONT.render(warning_text, 1, RED)
    WIN.blit(draw_sign, (player.x -20, player.y -40))
    pygame.display.update()

#red controls
def red_handle_movement(keys_pressed, red, RED_VEL):
        if keys_pressed[pygame.K_a] and red.x - RED_VEL>=0: #LEFT
            red.x -= RED_VEL
        if keys_pressed[pygame.K_w] and red.y - RED_VEL>=0: #UP
            red.y -= RED_VEL
        if keys_pressed[pygame.K_d] and red.x + RED_VEL<= 850: #RIGHT
            red.x += RED_VEL
        if keys_pressed[pygame.K_s] and red.y + RED_VEL<= HEIGHT -55: #DOWN
            red.y += RED_VEL

#yellow controls
def yellow_handle_movement(keys_pressed, yellow, YELLOW_VEL):
        if keys_pressed[pygame.K_LEFT] and yellow.x - YELLOW_VEL >= 0: #LEFT
            yellow.x -= YELLOW_VEL
        if keys_pressed[pygame.K_UP] and yellow.y - YELLOW_VEL>=0: #UP
            yellow.y -= YELLOW_VEL
        if keys_pressed[pygame.K_RIGHT] and yellow.x + YELLOW_VEL <= 850: #RIGHT
            yellow.x += YELLOW_VEL
        if keys_pressed[pygame.K_DOWN] and yellow.y + YELLOW_VEL <= HEIGHT - 55: #DOWN
            yellow.y += YELLOW_VEL

#bullets trajectories
def handle_bullets(red_bullets, yellow_bullets, red, yellow, BULLET_VEL, multiplier_red, multiplier_yellow, signal):
    #homing missiless
    x_displacement = int((yellow.x + SHIP_WIDTH/2) - (red.x + SHIP_WIDTH/2))
    y_displacement = int((yellow.y + SHIP_HEIGHT/2)- (red.y +SHIP_HEIGHT/2))
    displacement = sqrt(x_displacement**2 + y_displacement**2)
    x_velocity = (x_displacement/displacement) * BULLET_VEL
    y_velocity = (y_displacement/displacement) * BULLET_VEL

    for bullet in red_bullets:
        bullet.x += x_velocity * multiplier_red
        bullet.y += y_velocity * multiplier_red
        if yellow.colliderect(bullet):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            red_bullets.remove(bullet)
        
        #judge if exceed boundary
        elif bullet.x >= 950:
            red_bullets.remove(bullet)
        elif bullet.x <= -50:
            red_bullets.remove(bullet)
        elif bullet.y < -50:
            red_bullets.remove(bullet)
        elif bullet.y > 550:
            red_bullets.remove(bullet)
        #exception removal
        '''
        else:
            #red_bullets.remove(bullet)
            print("cai's bullet exception removal")
        if signal == False:
             red_bullets.remove(bullet)   
        '''
    for bullet in yellow_bullets:
        bullet.x -= x_velocity * multiplier_yellow
        bullet.y -= y_velocity * multiplier_yellow
        if red.colliderect(bullet):
            pygame.event.post(pygame.event.Event(RED_HIT))
            yellow_bullets.remove(bullet)
        elif bullet.x >= 950:
            yellow_bullets.remove(bullet)
        elif bullet.x <= -50:
            yellow_bullets.remove(bullet)
        elif bullet.y < -50:
            yellow_bullets.remove(bullet)
        elif bullet.y > 550:
            yellow_bullets.remove(bullet)
        #exception removal
        '''
        else:
            #yellow_bullets.remove(bullet)
            print("hong's bullet exception removal")
        if signal == False:
            yellow_bullets.remove(bullet)   
        '''

def main():
    #def hitbox
    red = pygame.Rect(100, 300, SHIP_WIDTH, SHIP_HEIGHT)
    yellow = pygame.Rect(700, 300, SHIP_WIDTH, SHIP_HEIGHT)

    #bullets
    red_bullets = []
    yellow_bullets = []

    #health
    red_max_hp = 10
    yellow_max_hp = 10
    red_hp = 10
    yellow_hp = 10

    #VELs
    YELLOW_VEL = 6
    RED_VEL = 6
    #velocity
    BULLET_VEL = 8
    MAX_BULLETS_RED = 3
    MAX_BULLETS_YELLOW = 3
    grant =0
    bullet_length_red = 10
    bullet_size_red = 5
    multiplier_red = 1
    multiplier_yellow = 1

    #ability charge
    red_ability_charge = 20
    yellow_ability_charge = 20
    red_ability_charge_max = 100
    yellow_ability_charge_max = 100

    clock = pygame.time.Clock()

    #timer
    current_time = 0
    button_pressed_time = 0
    time_left = 0

    signal = True
    winner_text = ''
    run = True
    grantis = 0
    grant = 0
    while run:
        #run the game at FPS
        clock.tick(FPS)


        current_time = pygame.time.get_ticks()
        time_left = 1800 - (current_time - button_pressed_time)
        if time_left >= 0:
            YELLOW_VEL = 12
            multiplier_yellow = 1.2
            TURBO.play()
        else:
            YELLOW_VEL = 6
            TURBO.stop()
            

        #ability self-charge
        if red_ability_charge <= red_ability_charge_max:
            red_ability_charge += 1/10
        if yellow_ability_charge <= yellow_ability_charge_max:
            yellow_ability_charge += 1/10  
        
        #when a key is pressed
        for event in pygame.event.get():
            #quit the game when close window key is pressed
            if event.type == pygame.QUIT:
                run = False

            #if "fire" button is pressed
            if event.type == pygame.KEYDOWN:

                #red gun
                if event.key == pygame.K_LCTRL and len(red_bullets) < MAX_BULLETS_RED:
                    bullet = pygame.Rect(red.x + 40, red.y + 26, bullet_length_red, bullet_size_red)
                    red_bullets.append(bullet)
                    BULLET_FIRE_SOUND.play()

                #red defence ability
                if event.key == pygame.K_TAB and red_ability_charge >= 40 and red_hp + 1 <= 10:
                    red_ability_charge -= 40
                    red_hp += 1
                    HEALING.play()
                elif event.key == pygame.K_TAB and red_ability_charge < 40:
                    warning_text = "Not Enough Energy!"
                    warning_sign(warning_text, red)
                
                #red offence ability
                if event.key == pygame.K_LSHIFT and red_ability_charge >= 60:
                    red_ability_charge -= 60
                    grant = 120
                    SUPPRESION.play()

                #yellow gun
                if event.key == pygame.K_RCTRL and len(yellow_bullets) < MAX_BULLETS_YELLOW:
                    bullet = pygame.Rect(yellow.x, yellow.y + 26, 10, 5)
                    yellow_bullets.append(bullet)
                    BULLET_FIRE_SOUND.play()
                #yellow defence ability
                if event.key == pygame.K_RALT and yellow_ability_charge >= 20:
                    yellow_ability_charge -= 20
                    button_pressed_time = pygame.time.get_ticks()
                #yellow offence
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 75:
                    yellow_ability_charge -= 75
                    yellow.x = red.x - 50
                    yellow.y = red.y - 10
                    #disarm
                    grantis = 65
                    STRIKE.play()

            #if hit
            if event.type == RED_HIT:
                print("red is hit!")
                print(red_hp)
                red_hp -= 1
                BULLET_HIT_SOUND.play()           
            if event.type == YELLOW_HIT:
                print("yellow hit!")
                yellow_hp -= 1
                BULLET_HIT_SOUND.play()
        
        #suppresion
        if grant >0:
                MAX_BULLETS_RED = 15   
                bullet_length_red = 24
                bullet_size_red = 8
                multiplier_red = 0.8
                grant -= 1
        else:
            multiplier_red = 1
            MAX_BULLETS_RED = 3
            bullet_length_red = 10
            bullet_size_red = 5

        #blink
        if grantis > 0:
            MAX_BULLETS_RED = 0
            grantis -= 1
        elif grantis <= 0 and grant <= 0:
            MAX_BULLETS_RED = 3

        draw_winner(red_hp, yellow_hp, winner_text, red_score, yellow_score, red_bullets, yellow_bullets)
        
        #detect keyboard input
        keys_pressed = pygame.key.get_pressed()

        #spaceship flight control
        yellow_handle_movement(keys_pressed, yellow, YELLOW_VEL)
        red_handle_movement(keys_pressed, red, RED_VEL)
        #bullet trajectory
        handle_bullets(red_bullets, yellow_bullets, red, yellow,BULLET_VEL, multiplier_red, multiplier_yellow, signal)
        #display img
        draw_window(red, yellow, red_bullets, yellow_bullets, red_hp, yellow_hp, red_ability_charge, yellow_ability_charge)

    pygame.quit()

if __name__ == "__main__":
    main()