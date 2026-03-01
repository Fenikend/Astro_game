import pygame 
from constants import *
from logger import log_state
from player import Player


def main():
    
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")\
    
   
    
    
    
    


if __name__ == "__main__":
    pygame.init()
    main()
    clock=pygame.time.Clock()
    dt=0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)    
    player.draw(screen)
    while True:
       
        
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        screen.fill((0, 0, 0)) 
        player.draw(screen)  
        pygame.display.flip()
        dt=clock.tick(60) / 1000.0  # Convert milliseconds to seconds
        
        
