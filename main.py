import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *

def main():
    pygame.init()
    print("Starting Asteroids!")
    print (f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    center_x = SCREEN_WIDTH/2
    center_y = SCREEN_HEIGHT/2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Shot.containers = (shots,updatable,drawable)
    
    Asteroid.containers = (asteroids, updatable, drawable)
    
    AsteroidField.containers = (updatable)
    
    Player.containers = (updatable, drawable)
    
    player = Player(center_x,center_y,PLAYER_RADIUS)
    
    AsteroidField()
    
    
    x = 0
    
    clock = pygame.time.Clock()
    dt = 0
    
    while x == 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill(color=000)
        
        for i in drawable:
            i.draw(screen)
        
        pygame.display.flip()
        y = clock.tick(60)
        dt = y/1000
        updatable.update(dt)
        
        for j in asteroids:
            check = j.collision(player)
            if check == False:
                print ("Game Over!")
                return
            for h in shots:
                check_kill = h.collision(j)
                
                if check_kill == False:
                    j.split()
                    h.kill()


if __name__ == "__main__":
    main()
