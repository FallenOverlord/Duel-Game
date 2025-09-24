import pygame
from duelSettings import *


def draw_window(red, yellow, red_bullets, yellow_bullets, red_hp, yellow_hp, red_ability_charge, yellow_ability_charge, right_character, left_character,
                    red_left_shield, red_right_shield, rmissiles, frozen_time, mushrooms, batterys, red_aiming, lsnipers, red_forcefield_time, yellow_left_shield, yellow_right_shield,
                    yellow_aiming, rsnipers, yellowforcefield_time, lmissiles, left_frozen_time):
    #backgroundS 
    WIN.blit(SPACE_BACKGROUND, (0, 0)   )
    #WIN.fill((255, 255, 255))

    draw_info_bars(red, yellow,red_hp, yellow_hp, red_ability_charge, yellow_ability_charge)


    draw_yellow_character(right_character, yellow)
    draw_red_character(left_character, red)

    #bullets
    for bullet in red_bullets:
        pygame.draw.rect(WIN, RED, bullet)

    for bullet in yellow_bullets:
        pygame.draw.rect(WIN, YELLOW, bullet)
    
    for rmissile in rmissiles:
        draw_rmissiles(rmissile)
    for lmissile in lmissiles:
        draw_rmissiles(lmissile)

    if red_left_shield < red_right_shield:
        draw_right_shield(red)
    elif red_left_shield > red_right_shield:
        #left shield is active
        draw_left_shield(red)

    if yellow_left_shield < yellow_right_shield:
        #yellow mike has rightshield
        draw_right_shield(yellow)
    elif yellow_right_shield < yellow_left_shield:
        draw_left_shield(yellow)

    if frozen_time >0:
        draw_frost(red)
    if left_frozen_time >0:
        draw_frost(yellow)
    
    for mushroom in mushrooms:
        draw_mushroom(mushroom.x, mushroom.y)

    for battery in batterys:
        draw_battery(battery.x, battery.y)
    
    #if left candi is aiming
    if red_aiming:
        draw_rifle(red)
    if yellow_aiming:
        draw_rifle(yellow)

    #rifle shot
    for lsniper in lsnipers:
        draw_bullet(lsniper)
    for rsniper in rsnipers:
        draw_bullet(rsniper)

    #if red candy's forcefield is active
    if red_forcefield_time > 0:
        draw_forcefield(red)
    if yellowforcefield_time >0:
        draw_forcefield(yellow)
    pygame.display.update()




def draw_info_bars(red, yellow,red_hp, yellow_hp, red_ability_charge, yellow_ability_charge):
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

def draw_mushroom(x, y):
    WIN.blit(MUSHROOM, (x, y))

def draw_battery(x, y):
    WIN.blit(BATTERY, (x, y))

def draw_character(red, yellow):
    #characters
    WIN.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))
    WIN.blit(RED_SPACESHIP, (red.x, red.y))

def draw_left_shield(character):
    WIN.blit(SHIELD, (character.x-35, character.y))

def draw_right_shield(character):
    WIN.blit(SHIELD, (character.x+35, character.y))

def draw_rmissiles(rmissile):
    WIN.blit(MISSILE, (rmissile.x, rmissile.y))

def draw_frost(red):
    WIN.blit(FROST, (red.x, red.y-20))

def draw_rifle(character):
    WIN.blit(REFLE, (character.x, character.y))

def draw_bullet(object):
    WIN.blit(BULLET, (object.x, object.y))

def draw_forcefield(object):
    WIN.blit(FORCEFIELD, (object.x - 70, object.y - 60))
def draw_yellow_character(right_character, yellow):
    #determine which graph to load
    if right_character == "Bo":
        WIN.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))
    elif right_character == "Cai":
        WIN.blit(RED_SPACESHIP, (yellow.x, yellow.y))
    elif right_character == "Candy":
        WIN.blit(CANDY, (yellow.x, yellow.y))
    elif right_character == "Mike":
        WIN.blit(MIKE, (yellow.x, yellow.y))
    elif right_character == "Lau":
        WIN.blit(LAU, (yellow.x, yellow.y))

def draw_red_character(left_character, red):
    #determine which graph to load
    if left_character == "Bo":
        WIN.blit(YELLOW_SPACESHIP, (red.x, red.y))
    elif left_character == "Cai":
        WIN.blit(RED_SPACESHIP, (red.x, red.y))
    elif left_character == "Candy":
        WIN.blit(CANDY, (red.x, red.y))
    elif left_character == "Mike":
        WIN.blit(MIKE, (red.x, red.y))
    elif left_character == "Lau":
        WIN.blit(LAU, (red.x, red.y))

#choose Character
def chooseCharacter():
            left_chosen = False
            right_chosen = False

            while not (left_chosen and right_chosen):
                for event in pygame.event.get():
                    #quit the game when close window key is pressed
                    if event.type == pygame.QUIT:
                        run = False

                    #if button is pressed
                    if event.type == pygame.KEYDOWN:

                        #left side
                        if event.key == pygame.K_1:
                            print("Alex is chosen by left side")
                            left_character = "Bo"
                            left_chosen = True
                        if event.key == pygame.K_2:
                            print("Cai is chosen by left side")
                            left_character = "Cai"
                            left_chosen = True
                        if event.key == pygame.K_3:
                            print("Candi is chosen by left side")
                            left_character = "Candy"
                            left_chosen = True
                        if event.key == pygame.K_4:
                            print("Mike is chosen by left side")
                            left_character = "Mike"
                            left_chosen = True
                        if event.key == pygame.K_5:
                            print("Lau is chosen by left side")
                            left_character = "Lau"
                            left_chosen = True

                        #right side
                        if event.key == pygame.K_q:
                            print("Alex is chosen by right side")
                            right_character = "Bo"
                            right_chosen = True
                        if event.key == pygame.K_w:
                            print("Cai is chosen by right side")
                            right_character = "Cai"
                            right_chosen = True
                        if event.key == pygame.K_e:
                            print("Candi is chosen by right side")
                            right_character = "Candy"
                            right_chosen = True
                        if event.key == pygame.K_r:
                            print("Mike is chosen by right side")
                            right_character = "Mike"
                            right_chosen = True
                        if event.key == pygame.K_t:
                            print("Lau is chosen by right side")
                            right_character = "Lau"
                            right_chosen = True
            return left_character, right_character
