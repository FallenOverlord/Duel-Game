import pygame
from math import sqrt
from duelSettings import *
import choose
import equipments

# ! right mike unable to use shield heal bug
# minor bug fixes and updates

#pygame\duel\Assets\Grenade+1.mp3

pygame.init()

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

def handle_rmissile(red, yellow, rmissiles, lsnipers, red_aiming_time, rsnipers, yellow_aiming_time, lmissiles):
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

    for lmissile in lmissiles:
        lmissile.x += x_velocity
        lmissile.y += y_velocity
        if yellow.colliderect(lmissile):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            lmissiles.remove(lmissile)
        elif lmissile.x >= 950:
            lmissiles.remove(lmissile)
        elif lmissile.x <= 0:
            lmissiles.remove(lmissile)
        elif lmissile.y < 0:
            lmissiles.remove(lmissile)
        elif lmissile.y > 550:
            lmissiles.remove(lmissile)

    #for candy's sniper bullets
    for lsniper in lsnipers:
        lsniper.x += x_velocity * (int(red_aiming_time/50) * 3 + 3)
        lsniper.y += y_velocity * (int(red_aiming_time/50) * 3 + 3)
        if yellow.colliderect(lsniper):
            #hypened damage
            for i in range(min(int(red_aiming_time/100) + 3, 5)):
                pygame.event.post(pygame.event.Event(YELLOW_HIT))
            lsnipers.remove(lsniper)
        
        #judge if exceed boundary
        elif lsniper.x >= 950:
            lsnipers.remove(lsniper)
        elif lsniper.x <= -50:
            lsnipers.remove(lsniper)
        elif lsniper.y < -50:
            lsnipers.remove(lsniper)
        elif lsniper.y > 550:
            lsnipers.remove(lsniper)

    #for YELLOW candy's sniper bullets
    for rsniper in rsnipers:
        rsniper.x -= x_velocity * (int(yellow_aiming_time/50) * 3 + 3)
        rsniper.y -= y_velocity * (int(yellow_aiming_time/50) * 3 + 3)
        if red.colliderect(rsniper):
            #hypened damage
            for i in range(min(int(yellow_aiming_time/100) + 3, 5)):
                pygame.event.post(pygame.event.Event(RED_HIT))
            rsnipers.remove(rsniper)
        
        #judge if exceed boundary
        elif rsniper.x >= 950:
            rsnipers.remove(rsniper)
        elif rsniper.x <= -50:
            rsnipers.remove(rsniper)
        elif rsniper.y < -50:
            rsnipers.remove(rsniper)
        elif rsniper.y > 550:
            rsnipers.remove(rsniper)

#bullets trajectories
def handle_bullets(red_bullets, yellow_bullets, red, yellow, BULLET_VEL, multiplier_red, multiplier_yellow, red_left_shield, red_right_shield, yellow_left_shield, yellow_right_shield):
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
            #if mike's right shield is activated and the bullet is blocked
            if yellow_right_shield > 0 and bullet.x > yellow.x+30:
                pygame.event.post(pygame.event.Event(YELLOW_HEAL))
                BLOCK.play()
            #if mike's left shield is activated
            elif yellow_left_shield > 0 and bullet.x < yellow.x:
                pygame.event.post(pygame.event.Event(YELLOW_HEAL))
                BLOCK.play()
                
            else:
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

    #bullets
    red_bullets = []
    yellow_bullets = []
    rmissiles = []
    mushrooms = []
    batterys = []
    lsnipers = []
    rsnipers = []
    lmissiles = []
    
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
    bullet_length_yellow = 10
    bullet_size_red = 5
    bullet_size_yellow = 5
    multiplier_red = 1
    multiplier_yellow = 1

    #ability charge
    red_ability_charge = 20
    yellow_ability_charge = 20
    red_ability_charge_max = 100
    yellow_ability_charge_max = 100

    clock = pygame.time.Clock()

    winner_text = ''
    run = True
    grantis = 0
    grant = 0
    red_aiming = 0
    red_aiming_time = 0
    yellow_aiming = 0
    yellow_aiming_time = 0
    yellow_forcefield_time = 0
    red_forcefield_time = 0
    red_left_shield =  0
    red_right_shield = 0
    red_shield_active = 0
    yellow_left_shield = 0
    yellow_right_shield = 0
    yellow_shield_active = 0

    frozen_time =0
    left_frozen_time = 0
    mushroom_time = 0
    battery_time = 0
    red_turbo_time = 0
    yellow_turbo_time =0
    red_disarm_time = 0
    yellow_disarm_time = 0
    yellow_suppression_time = 0

    #Choose Character Stage
    
    # Character selection
    font = pygame.font.Font(None, 36)
    instructions = [
        "Bo VS Cai: The Ultimate Battle",
        "",
        "Choose Your Player",
        "Left Player: press 1 to choose Bo 2-Cai 3-Candy 4-Mike 5-Lau",
        "Right Player: press Q to choose Bo W-Cai E-Candy R-Mike T-Lau",
        "",
        "Game Control",
        "Left Player movement: AWSD     Fire: LCtr(Left Control)",
        "            skill1: TAB    Skill2: LShift(Left Shift)",
        "Right Player movement: arrow   keys Fire:RCtr(Right Control)",
        "            skill1: ALT    Skill2: RShift(Right Shift)",
        "",
        "1/Q: Bo -- Assassin, fast, good at offence",
        "2/W: Cai -- Fighter, wellrounded",
        "3/W: Candy -- Sniper, long range",
        "4/R: Mike -- Tank, hard to die",
        "5/T: Lau -- Wizard, slow enemy down"

    ]
    choosing_character = True
    while choosing_character:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                choosing_character = False
        
        WIN.fill((0, 0, 0))
        y_offset = 10  # Start from the top of the screen
        for line in instructions:
            instruction_surface = font.render(line, True, (255, 255, 255))
            WIN.blit(instruction_surface, (10, y_offset))  # Display each line with an increasing y_offset
            y_offset += 40  # Move down for the next line
        
        pygame.display.update()


        left_character, right_character = choose.chooseCharacter()

        if left_character and right_character:
            choosing_character = False

    while run:
        #run the game at FPS
        clock.tick(FPS)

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
                if red_disarm_time > 0:
                    pass
                else:
                    if event.key == pygame.K_LCTRL and len(red_bullets) < MAX_BULLETS_RED:
                        bullet = pygame.Rect(red.x + 40, red.y + 26, bullet_length_red, bullet_size_red)
                        red_bullets.append(bullet)
                        BULLET_FIRE_SOUND.play()

                #Cai's defence ability
                if event.key == pygame.K_TAB and red_ability_charge >= 40 and red_hp + 1 <= 10 and left_character == "Cai":
                    red_ability_charge -= 40
                    red_hp += 1
                    HEALING.play()
                #Cai's offence ability
                if event.key == pygame.K_LSHIFT and red_ability_charge >= 60 and left_character == "Cai":
                    red_ability_charge -= 60
                    grant = 120
                    SUPPRESION.play()

                #YELLOW HongBo: TUrbo
                if event.key == pygame.K_TAB and red_ability_charge >= 20 and red_turbo_time==0 and left_character == "Bo":
                    red_ability_charge -= 20
                    red_turbo_time += 120
                #Yellow HongBo: Backstab
                if event.key == pygame.K_LSHIFT and red_ability_charge >= 70 and left_character == "Bo":
                    red_ability_charge -= 70
                    red.y = yellow.y
                    #deciding which way is the back
                    if red.x < yellow.x:
                        red.x = yellow.x +50
                    else:
                        #red is to the right of yellow
                        red.x = yellow.x -50
                    #disarm
                    yellow_disarm_time += 65
                    STRIKE.play()

                #Candy: Focused Shot
                if event.key == pygame.K_TAB and red_ability_charge >= 50 and red_aiming == 0 and left_character == "Candy":
                    red_ability_charge -= 50
                    #start aiming
                    red_aiming = 1
                    red_aiming_time = 0
                    lsnipers = []
                    lsniper = pygame.Rect(red.x + 40, red.y + 26, 50, 50)
                    FIRE.play()
                if event.key == pygame.K_TAB and red_aiming == 1 and red_aiming_time>0 and left_character == "Candy":
                    #start aiming
                    lsnipers.append(lsniper)
                    red_aiming = 0
                    READY.play()
                #Candy: force field
                if event.key == pygame.K_LSHIFT and red_ability_charge >= 30 and red_forcefield_time <= 0 and left_character == "Candy":
                    red_ability_charge -= 30
                    red_forcefield_time += 150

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
                        red_left_shield = red_right_shield + 150
                        red_right_shield = 0
                    #current shield in the left
                    elif red_left_shield > red_right_shield:
                        #switch to the right
                        red_right_shield = red_left_shield + 150
                        red_left_shield = 0
                    #shield not active
                    else:
                        red_ability_charge += 30
                #Yellow LAU: Big Boom
                if event.key == pygame.K_TAB and red_ability_charge >= 50 and left_character == "Lau":
                    red_ability_charge -= 50
                    lmissile = pygame.Rect(red.x, red.y + 26, 250, 250)
                    lmissiles.append(lmissile)
                    BULLET_FIRE_SOUND.play()
                #YELLOW LAU: Freeze
                if event.key == pygame.K_LSHIFT and red_ability_charge >= 30 and left_character == "Lau":
                    left_frozen_time += 180
                    red_ability_charge -= 30
                    FREEZE.play()







                #yellow gun
                if event.key == pygame.K_RCTRL and yellow_disarm_time>0:
                    pass
                elif event.key == pygame.K_RCTRL and len(yellow_bullets) < MAX_BULLETS_YELLOW:
                    bullet = pygame.Rect(yellow.x, yellow.y + 26, bullet_length_yellow, bullet_size_yellow)
                    yellow_bullets.append(bullet)
                    BULLET_FIRE_SOUND.play()

                #YELLOW CAI: Heal
                if event.key == pygame.K_RALT and yellow_ability_charge >= 40 and yellow_hp + 1 <= 10 and right_character == "Cai":
                    yellow_ability_charge -= 40
                    yellow_hp += 1
                    HEALING.play()
                #YELLOW CAI: Suppresion Fire
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 60 and right_character == "Cai":
                    yellow_ability_charge -= 60
                    yellow_suppression_time = 120
                    SUPPRESION.play()

                #YELLOW HongBo: TUrbo
                if event.key == pygame.K_RALT and yellow_ability_charge >= 20 and yellow_turbo_time==0 and right_character == "Bo":
                    yellow_ability_charge -= 20
                    yellow_turbo_time += 120
                #Yellow HongBo: Backstab
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 70 and right_character == "Bo":
                    yellow_ability_charge -= 70
                    yellow.y = red.y
                    #deciding which way is the back
                    if red.x < yellow.x:
                        yellow.x = red.x -50
                    else:
                        #red is to the right of yellow
                        yellow.x = red.x +50
                    #disarm
                    red_disarm_time += 65
                    STRIKE.play()

                #Yellow LAU: Big Boom
                if event.key == pygame.K_RALT and yellow_ability_charge >= 50 and right_character == "Lau":
                    yellow_ability_charge -= 50
                    rmissile = pygame.Rect(yellow.x, yellow.y + 26, 250, 250)
                    rmissiles.append(rmissile)
                    BULLET_FIRE_SOUND.play()
                #YELLOW LAU: Freeze
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 30 and right_character == "Lau":
                    frozen_time += 180
                    yellow_ability_charge -= 30
                    FREEZE.play()
                #:YELLOW Mike shield
                if event.key == pygame.K_RALT and yellow_ability_charge >= 50 and yellow_shield_active == 0 and right_character == "Mike":
                    yellow_ability_charge -= 50
                    #detect opponent sides
                    if yellow.x > red.x:
                        #opponent is to the left of mike
                        yellow_left_shield += 350
                    else:
                        #opponent is to the right of mike
                        yellow_right_shield += 350
                # Mike: switch side
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >=30 and right_character == "Mike":
                    yellow_ability_charge -= 30
                    #current shield in the right
                    if yellow_right_shield > yellow_left_shield:
                        #switch to the left
                        yellow_left_shield = yellow_right_shield + 150
                        yellow_right_shield = 0
                    #current shield in the left
                    elif yellow_left_shield > yellow_right_shield:
                        #switch to the right
                        yellow_right_shield = yellow_left_shield + 150
                        yellow_left_shield = 0
                    #shield not active
                    else:
                        yellow_ability_charge += 30
                #Yellow Candy: Focused Shot
                if event.key == pygame.K_RSHIFT and yellow_ability_charge >= 50 and yellow_aiming == 0 and right_character == "Candy":
                    yellow_ability_charge -= 50
                    #start aiming
                    yellow_aiming = 1
                    yellow_aiming_time = 0
                    rsnipers = []
                    rsniper = pygame.Rect(yellow.x + 40, yellow.y + 26, 50, 50)
                    FIRE.play()
                if event.key == pygame.K_RSHIFT and yellow_aiming == 1 and yellow_aiming_time>0 and right_character == "Candy":
                    #start aiming
                    rsnipers.append(rsniper)
                    yellow_aiming = 0
                    READY.play()
                if event.key == pygame.K_RALT and yellow_ability_charge >= 30 and yellow_forcefield_time <= 0 and right_character == "Candy":
                    yellow_ability_charge -= 30
                    yellow_forcefield_time += 150


            #if hit
            if event.type == RED_HIT:
                red_hp -= 1
                BULLET_HIT_SOUND.play()
            if event.type == RED_HEAL and red_hp <= 10:
                red_hp += 1
            if event.type == YELLOW_HIT:
                yellow_hp -= 1
                BULLET_HIT_SOUND.play()
            if event.type == YELLOW_HEAL and yellow_hp <= 10:
                yellow_hp += 1
        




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
        elif red_aiming:
            RED_VEL = 0
            multiplier_yellow = 0.3
            YELLOW_VEL = 5
        elif red_turbo_time>0 and left_character == "Bo":
            RED_VEL = 8
            red_turbo_time -= 1
        else:
            multiplier_red = 1
            multiplier_yellow = 1
            MAX_BULLETS_RED = 3
            bullet_length_red = 10
            bullet_size_red = 5
            RED_VEL = 6
            YELLOW_VEL = 6

        #Candy: Focused Shot
        if red_aiming:
            red_aiming_time += 1
        if yellow_aiming:
            yellow_aiming_time += 1
    
        #Candy: Force Field
        if red_forcefield_time >0:
            red_forcefield_time -= 1
            #candy force field is active
            if sqrt(((yellow.x + SHIP_WIDTH/2) - (red.x + SHIP_WIDTH/2))**2 +((yellow.y + SHIP_HEIGHT/2)- (red.y +SHIP_HEIGHT/2))**2) <= 200:
                #within the force field
                yellow.x += (yellow.x - red.x)/2
                yellow.y += (yellow.y - red.y)/2
                pygame.event.post(pygame.event.Event(YELLOW_HIT))
                red_forcefield_time -= 25
                #sound effect
        #Candy: Force Field
        if yellow_forcefield_time >0:
            yellow_forcefield_time -= 1
            #candy force field is active
            if sqrt(((yellow.x + SHIP_WIDTH/2) - (red.x + SHIP_WIDTH/2))**2 +((yellow.y + SHIP_HEIGHT/2)- (red.y +SHIP_HEIGHT/2))**2) <= 200:
                #within the force field
                red.x -= (yellow.x - red.x)/2
                red.y -= (yellow.y - red.y)/2
                pygame.event.post(pygame.event.Event(RED_HIT))
                yellow_forcefield_time -= 25
                #sound effect

        #if suppression is active
        if yellow_suppression_time > 0 and right_character == "Cai":
            #
            MAX_BULLETS_YELLOW = 15   
            bullet_length_yellow= 24
            bullet_size_yellow = 8
            multiplier_yellow = 0.8
            yellow_suppression_time -= 1
        elif yellow_aiming:
            YELLOW_VEL = 0
            RED_VEL = 5
            multiplier_red = 0.3
        elif yellow_turbo_time >0 and right_character == "Bo":
            yellow_turbo_time -= 1
            YELLOW_VEL = 8
        elif left_frozen_time >0 and left_character == "Lau":
            bullet_length_yellow = 2
            bullet_size_yellow = 4
            multiplier_yellow = 0.4
            MAX_BULLETS_YELLOW = 2
            YELLOW_VEL = 5
            left_frozen_time -= 1
        else:
            MAX_BULLETS_YELLOW = 3
            bullet_length_yellow= 10
            bullet_size_yellow = 5
            multiplier_yellow = 1
            YELLOW_VEL = 6

        if red_left_shield > red_right_shield:
            red_left_shield -= 1
            red_shield_active = 1
        elif red_left_shield < red_right_shield:
            red_right_shield -= 1
            red_shield_active = 1
        else:
            red_shield_active = 0
        #YELLOW Mike: SHEILD
        if yellow_right_shield > yellow_left_shield:
            #his shield is to his right
            yellow_right_shield -= 1
        #current shield in the left
        elif yellow_left_shield > yellow_right_shield:
            #his shield is to his left
            yellow_left_shield -= 1
        #shield not active
        else:
            yellow_shield_active = 0

        #disarm: RED (changes in RED involving its max bullets)
        if red_disarm_time > 0:
            red_disarm_time -= 1
        elif yellow_disarm_time >0:
            yellow_disarm_time -= 1

        draw_winner(red_hp, yellow_hp, winner_text, red_score, yellow_score, red_bullets, yellow_bullets)
        
        #detect keyboard input
        keys_pressed = pygame.key.get_pressed()

        #spaceship flight control
        yellow_handle_movement(keys_pressed, yellow, YELLOW_VEL)
        red_handle_movement(keys_pressed, red, RED_VEL)
        #bullet trajectory
        handle_bullets(red_bullets, yellow_bullets, red, yellow,BULLET_VEL, multiplier_red, multiplier_yellow, red_left_shield, red_right_shield, yellow_left_shield, yellow_right_shield)
        handle_rmissile(red, yellow, rmissiles, lsnipers, red_aiming_time, rsnipers, yellow_aiming_time, lmissiles)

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
        choose.draw_window(red, yellow, red_bullets, yellow_bullets, red_hp, yellow_hp, red_ability_charge, yellow_ability_charge, right_character, left_character,
                    red_left_shield, red_right_shield, rmissiles, frozen_time, mushrooms, batterys, red_aiming, lsnipers, red_forcefield_time, yellow_left_shield, yellow_right_shield,
                    yellow_aiming, rsnipers, yellow_forcefield_time, lmissiles, left_frozen_time)

    pygame.quit()




if __name__ == "__main__":
    main()