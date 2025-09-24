import pygame
import os
from math import sqrt
from duelSettings import *
import choose
import equipments

# mike shield switch update


pygame.init()

#fill the screen with RGB collors
#update the display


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

def handle_rmissile(red, yellow, rmissiles):
    #homing missiless
    x_displacement = int((yellow.x + SHIP_WIDTH/2) - (red.x + SHIP_WIDTH/2))
    y_displacement = int((yellow.y + SHIP_HEIGHT/2)- (red.y +SHIP_HEIGHT/2))
    displacement = sqrt(x_displacement**2 + y_displacement**2)
    x_velocity = (x_displacement/displacement) 
    y_velocity = (y_displacement/displacement)

    for rmissile in rmissiles:
        rmissile.x -= x_velocity
        rmissile.y -= y_velocity
        if red.colliderect(rmissile):
            pygame.event.post(pygame.event.Event(RED_HIT))
            pygame.event.post(pygame.event.Event(RED_HIT))
            rmissiles.remove(rmissile)
        elif rmissile.x >= 950:
            rmissiles.remove(rmissile)
        elif rmissile.x <= 0:
            rmissiles.remove(rmissile)
        elif rmissile.y < 0:
            rmissiles.remove(rmissile)
        elif rmissile.y > 550:
            rmissiles.remove(rmissile)

#bullets trajectories
def handle_bullets(red_bullets, yellow_bullets, red, yellow, BULLET_VEL, multiplier_red, multiplier_yellow, red_left_shield, red_right_shield):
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


    for bullet in yellow_bullets:
        bullet.x -= x_velocity * multiplier_yellow
        bullet.y -= y_velocity * multiplier_yellow

                


        if red.colliderect(bullet):
            
            #if mike's right shield is activated and the bullet is blocked
            if red_right_shield > 0 and bullet.x > red.x+30:
                pygame.event.post(pygame.event.Event(RED_HEAL))
                BLOCK.play()
            #if mike's left shield is activated
            elif red_left_shield > 0 and bullet.x < red.x:
                pygame.event.post(pygame.event.Event(RED_HEAL))
                BLOCK.play()
                
            else:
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
    

def main():
    #def hitbox
    red = pygame.Rect(100, 300, SHIP_WIDTH, SHIP_HEIGHT)
    yellow = pygame.Rect(700, 300, SHIP_WIDTH, SHIP_HEIGHT)

    left_shield_object = pygame.Rect(red.x+35, red.y, 200 ,500)
    #bullets
    red_bullets = []
    yellow_bullets = []
    rmissiles = []
    mushrooms = []
    batterys = []
    
    #health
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
    left_Candy_Control = 0
    left_Candy_Suck = 0
    red_left_shield =  0
    red_right_shield = 0
    red_shield_active = 0

    frozen_time =0
    mushroom_time = 0
    battery_time = 0
    disarm_time = 0
    #Choose Character Stage
    left_character, right_character = choose.chooseCharacter()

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
                if disarm_time > 0:
                    pass
                else:
                    if event.key == pygame.K_LCTRL and len(red_bullets) < MAX_BULLETS_RED:
                        bullet = pygame.Rect(red.x + 40, red.y + 26, bullet_length_red, bullet_size_red)
                        red_bullets.append(bullet)
                        BULLET_FIRE_SOUND.play()

                #red defence ability
                if event.key == pygame.K_TAB and red_ability_charge >= 40 and red_hp + 1 <= 10 and left_character == "Cai":
                    red_ability_charge -= 40
                    red_hp += 1
                    HEALING.play()
                elif event.key == pygame.K_TAB and red_ability_charge < 40 and left_character == "Cai":
                    warning_text = "Not Enough Energy!"
                    warning_sign(warning_text, red)
                
                #red offence ability
                if event.key == pygame.K_LSHIFT and red_ability_charge >= 60 and left_character == "Cai":
                    red_ability_charge -= 60
                    grant = 120
                    SUPPRESION.play()


                #yellow defence ability
                if event.key == pygame.K_TAB and red_ability_charge >= 20 and left_character == "Bo":
                    red_ability_charge -= 20
                    button_pressed_time = pygame.time.get_ticks()
                #yellow offence
                if event.key == pygame.K_LSHIFT and red_ability_charge >= 75 and left_character == "Bo":
                    red_ability_charge -= 75
                    red.x = yellow.x - 50
                    red.y = yellow.y - 10
                    #disarm
                    grantis = 65
                    STRIKE.play()

                #Candy
                if event.key == pygame.K_TAB and red_ability_charge >= 40 and left_character == "Candy":
                    red_ability_charge -= 40
                    left_Candy_Control += 10



                if event.key == pygame.K_LSHIFT and red_ability_charge >= 60 and left_character == "Candy":
                    red_ability_charge -= 80
                    left_Candy_Suck += 100


                #:Mike shield
                if event.key == pygame.K_TAB and red_ability_charge >= 50 and red_shield_active == 0 and left_character == "Mike":
                    red_ability_charge -= 50
                    #detect opponent sides
                    if yellow.x < red.x:
                        #opponent is to the left of mike
                        red_left_shield += 350
                    else:
                        #opponent is to the right of mike
                        red_right_shield += 350

                # Mike: switch side
                if event.key == pygame.K_LSHIFT and red_ability_charge >=30 and left_character == "Mike":
                    red_ability_charge -= 30
                    #current shield in the right
                    if red_right_shield > red_left_shield:
                        #switch to the left
                        red_left_shield = red_right_shield
                        red_right_shield = 0
                    #current shield in the left
                    elif red_left_shield > red_right_shield:
                        #switch to the right
                        red_right_shield = red_left_shield
                        red_left_shield = 0
                    #shield not active
                    else:
                        red_ability_charge += 30






                #red defence ability
                if event.key == pygame.K_RALT and yellow_ability_charge >= 40 and yellow_hp + 1 <= 10 and right_character == "Cai":
                    yellow_ability_charge -= 40
                    yellow_hp += 1
                    HEALING.play()
                elif event.key == pygame.K_RALT and yellow_ability_charge < 40 and right_character == "Cai":
                    warning_text = "Not Enough Energy!"
                    warning_sign(warning_text, yellow)
                
                #red offence ability
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 60 and right_character == "Cai":
                    yellow_ability_charge -= 60
                    grant = 120
                    SUPPRESION.play()

                #yellow gun
                if event.key == pygame.K_RCTRL and len(yellow_bullets) < MAX_BULLETS_YELLOW:
                    bullet = pygame.Rect(yellow.x, yellow.y + 26, 10, 5)
                    yellow_bullets.append(bullet)
                    BULLET_FIRE_SOUND.play()
                #yellow defence ability
                if event.key == pygame.K_RALT and yellow_ability_charge >= 20 and right_character == "Bo":
                    yellow_ability_charge -= 20
                    button_pressed_time = pygame.time.get_ticks()
                #yellow offence
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 75 and right_character == "Bo":
                    yellow_ability_charge -= 75
                    yellow.x = red.x - 50
                    yellow.y = red.y - 10
                    #disarm
                    disarm_time += 65
                    STRIKE.play()

                if event.key == pygame.K_RALT and yellow_ability_charge >= 50 and right_character == "Lau":
                    yellow_ability_charge -= 50
                    rmissile = pygame.Rect(yellow.x, yellow.y + 26, 250, 250)
                    rmissiles.append(rmissile)
                    BULLET_FIRE_SOUND.play()

                #yellow offence
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 30 and right_character == "Lau":
                    frozen_time += 180
                    yellow_ability_charge -= 30
                    FREEZE.play()

            #if hit
            if event.type == RED_HIT:
                print("red is hit!")
                print(red_hp)
                red_hp -= 1
                BULLET_HIT_SOUND.play()  
            if event.type == RED_HEAL and red_hp <= 10:
                print("red healling")
                red_hp += 1
            if event.type == YELLOW_HIT:

                if left_Candy_Suck > 0:
                    red_hp += 1
                    yellow_hp -= 1
                else:
                    print("yellow hit!")
                    yellow_hp -= 1

                    BULLET_HIT_SOUND.play()

        #suppresion
        if grant >0 and left_character == "Cai":
                MAX_BULLETS_RED = 15   
                bullet_length_red = 24
                bullet_size_red = 8
                multiplier_red = 0.8
                grant -= 1
        elif frozen_time >0 and right_character == "Lau":
            bullet_length_red = 2
            bullet_size_red = 4
            multiplier_red = 0.4
            MAX_BULLETS_RED = 2
            RED_VEL = 5
            frozen_time -= 1
        elif left_Candy_Control >0 and left_character == "Candy":
                MAX_BULLETS_RED = 1
                bullet_length_red = 180
                bullet_size_red = 2
                multiplier_red = 8.8
                left_Candy_Control -= 1
        else:
            multiplier_red = 1
            MAX_BULLETS_RED = 3
            bullet_length_red = 10
            bullet_size_red = 5
            RED_VEL = 6

        if disarm_time >0:
            disarm_time -= 1

        if left_Candy_Suck > 0:
                MAX_BULLETS_RED = 1
                left_Candy_Suck -= 1


        if red_left_shield > red_right_shield:
            red_left_shield -= 1
            red_shield_active = 1
        elif red_left_shield < red_right_shield:
            red_right_shield -= 1
            red_shield_active = 1
        else:
            red_shield_active = 0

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
        handle_bullets(red_bullets, yellow_bullets, red, yellow,BULLET_VEL, multiplier_red, multiplier_yellow, red_left_shield, red_right_shield)
        handle_rmissile(red, yellow, rmissiles)

        if mushroom_time > 480:
            mushrooms = equipments.healing_mushrooms(mushrooms)
            mushroom_time = 0

        else:
            mushroom_time += 1

        if battery_time > 380:
            batterys = equipments.healing_mushrooms(batterys)
            battery_time = 0

        else:
            battery_time += 1

        red_hp, yellow_hp = equipments.handle_mushrooms(red, yellow, mushrooms, red_hp, yellow_hp)
        red_ability_charge, yellow_ability_charge = equipments.handle_supercharge(red, yellow, batterys, red_ability_charge, yellow_ability_charge)
        #display img
        choose.draw_window(red, yellow, red_bullets, yellow_bullets, red_hp, yellow_hp, red_ability_charge, yellow_ability_charge, right_character, left_character, red_left_shield, red_right_shield, rmissiles, frozen_time, mushrooms, batterys)

    pygame.quit()

if __name__ == "__main__":
    main()