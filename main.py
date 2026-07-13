import pygame
import constants
from logger import log_state
from logger import log_event
from player import Player
import asteroid
from asteroidfield import AsteroidField
import circleshape
import sys
import shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    shot.Shot.containers = (updatable, drawable, shots)
    asteroid_instance = AsteroidField()
    player_instance = Player((constants.SCREEN_WIDTH / 2), (constants.SCREEN_HEIGHT / 2))
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt = clock.tick(60) / 1000
        updatable.update(dt)
        for rock in asteroids:
            if circleshape.CircleShape.collides_with(rock, player_instance) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for bullets in shots:
                if circleshape.CircleShape.collides_with(bullets, rock) == True:
                    log_event("asteroid_shot")
                    rock.split()
                    bullets.kill()
        for drawing in drawable:
            drawing.draw(screen)
        pygame.display.flip()

if __name__ == "__main__":
    main()

