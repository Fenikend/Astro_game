import pygame 
from constants import *
from logger import log_state,log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")\
    
   
    
    
    
    


if __name__ == "__main__":
    pygame.init()
    main()
    asteroids=pygame.sprite.Group()
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    shots=pygame.sprite.Group()
    AsteroidField.containers=(updatable,)
    Player.containers=(updatable,drawable)
    Asteroid.containers=(asteroids,updatable,drawable)
    Shot.containers=(shots,updatable,drawable)
    clock=pygame.time.Clock()
    dt=0
    asteroid_field=AsteroidField()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)    
    
    while True:
       
        
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        dt=clock.tick(60) / 1000.0 
        screen.fill((0, 0, 0)) 
        for entity in updatable:
            entity.update(dt)
        for asteroid in asteroids:
            if asteroid.collide_with(player):
                log_event("player_hit")
                print("Game_over")
                sys.exit()
            for shot in shots:
                if asteroid.collide_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        for entity in drawable:
            entity.draw(screen)
        pygame.display.flip()
         # Convert milliseconds to seconds
        
        
