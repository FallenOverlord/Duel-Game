import pygame
from duelSettings import *
import random

def healing_mushrooms( mushrooms):
    xlocation = random.randint(100, 800)
    ylocation = random.randint(100, 400)
    mushroom = pygame.Rect(xlocation, ylocation, SHIP_WIDTH/2, SHIP_HEIGHT/2)
    mushrooms.append(mushroom)

    return mushrooms


def handle_mushrooms(red, yellow, mushrooms, red_hp, yellow_hp):
    for mushroom in mushrooms:
        if red.colliderect(mushroom):
            EAT.play()
            red_hp += 1
            mushrooms.remove(mushroom)
        if yellow.colliderect(mushroom):
            EAT.play()
            yellow_hp += 1
            mushrooms.remove(mushroom)

    return red_hp, yellow_hp

def supercharge(batterys):
    xlocation = random.randint(0, 900)
    ylocation = random.randint(0, 500)
    battery = pygame.Rect(xlocation, ylocation, SHIP_WIDTH/2, SHIP_HEIGHT/2)
    batterys.append(battery)

    return batterys

def handle_supercharge(red, yellow, batterys, red_ability_charge, yellow_ability_charge):
    for battery in batterys:
        if red.colliderect(battery):
            CAHRGE.play()
            
            if red_ability_charge + 40 > 100:
                red_ability_charge = 100
            else:
                red_ability_charge += 40
            batterys.remove(battery)
        if yellow.colliderect(battery):
            
            if yellow_ability_charge +40 > 100:
                yellow_ability_charge = 100
            else:
                yellow_ability_charge += 40
            CAHRGE.play()
            batterys.remove(battery)

    return red_ability_charge, yellow_ability_charge

