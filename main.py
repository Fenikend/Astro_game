import pygame 
from constants import *
from logger import log_state



def main():
    
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    


if __name__ == "__main__":
    pygame.init()
    clock=pygame.time.Clock()
    dt=0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    while True:
        main()
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        screen.fill((0, 0, 0))   
        pygame.display.flip()
        dt=clock.tick(60) / 1000.0  # Convert milliseconds to seconds
        
        
