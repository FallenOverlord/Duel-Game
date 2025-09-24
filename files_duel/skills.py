import pygame
from duelSettings import *

def red_skill(red, red_bullets, bullet_length_red, bullet_size_red, MAX_BULLETS_RED):
    #when a key is pressed
    for event in pygame.event.get():
        #quit the game when close window key is pressed
        if event.type == pygame.QUIT:
            run = False

        #if button is pressed
        if event.type == pygame.KEYDOWN:

            #red gun
            if event.key == pygame.K_LCTRL and len(red_bullets) < MAX_BULLETS_RED:
                bullet = pygame.Rect(red.x + 40, red.y + 26, bullet_length_red, bullet_size_red)
                red_bullets.append(bullet)
                BULLET_FIRE_SOUND.play()

    return red_bullets

'''
            #red defence ability
            if event.key == pygame.K_LALT and red_ability_charge >= 40 and red_hp + 1 <= 10:
                print("left skill 1")
            elif event.key == pygame.K_LALT and red_ability_charge < 40:
                print("no energy")   
            #red offence ability
            if event.key == pygame.K_LSHIFT and red_ability_charge >= 60:
                print("left skill 2")
'''

def yellow_skill(yellow, yellow_bullets, MAX_BULLETS_YELLOW):

    #when a key is pressed
    for event in pygame.event.get():
        #quit the game when close window key is pressed
        if event.type == pygame.QUIT:
            run = False

        #if button is pressed
        if event.type == pygame.KEYDOWN:

            #yellow gun
            if event.key == pygame.K_RCTRL and len(yellow_bullets) < MAX_BULLETS_YELLOW:
                bullet = pygame.Rect(yellow.x, yellow.y + 26, 10, 5)
                yellow_bullets.append(bullet)
                BULLET_FIRE_SOUND.play()
    
    return yellow_bullets

'''
            #yellow defence ability
            if event.key == pygame.K_RALT and yellow_ability_charge >= 20:
                print("right skill 1")
            #yellow offence
            if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 75:
                print("right skill 2")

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
'''