#bullets trajectories
def handle_bullets(red_bullets, yellow_bullets, red, yellow, BULLET_VEL, multiplier_red, multiplier_yellow, red_bullet_dir, yellow_bullet_dir):
    #homing missiless
    x_displacement = int((yellow.x) - (red.x))
    y_displacement = int((yellow.y ) - (red.y))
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