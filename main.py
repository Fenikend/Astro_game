import pygame 
from constants import *
from logger import log_state


def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 
    


if __name__ == "__main__":
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    while True:
        main()
        log_state()
        
        screen.fill((0, 0, 0))  # Clear the screen with black 
        pygame.display.flip()
        
