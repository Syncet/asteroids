import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import*
import sys
from shot import Shot


def main():
    print("Starting Asteroids!")
    print("Screen width: " + str(SCREEN_WIDTH))
    print("Screen height: " + str(SCREEN_HEIGHT))
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shoot = pygame.sprite.Group()


    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    
    
    Asteroid.containers = (asteroids, updatable, drawable)
    
    
    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()
    Shot.containers = (updatable, drawable, shoot)
    
    shots_fired = []
    #GAME LOOP V
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if player.timer <0:
                    new_shot = Shot(*player.position, SHOT_RADIUS, pygame.math.Vector2(0,1).rotate(player.rotation) * PLAYER_SHOOT_SPEED)
                    shots_fired.append(new_shot)
                    player.timer = PLAYER_SHOOT_COOLDOWN
        screen.fill("black")
        for thing in drawable:
            thing.draw(screen)
        for thing in updatable:
            thing.update(dt)            
        for thing in asteroids:
            if thing.collision(player) is True:
                print("Game Over!")
                sys.exit()
            for shot in shots_fired:
                if thing.collision(shot):
                    thing.split()  
                    shot.kill()
                    shots_fired.remove(shot)
                    
        player.timer -= dt
        
          
        

        pygame.display.flip()
        dt = clock.tick(60) / 1000
   


if __name__ == "__main__":
    main()
