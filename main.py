import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))    
    VERSION = pygame.version.ver
    print(f"Starting Asteroids with pygame version: {VERSION}!")
    print(f"""Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}""")

    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    # Player is the name of the class, not an instance of it
    # This must be done before any Player objects are created
    Player.containers = (updatable, drawable)

    player = Player(x = SCREEN_WIDTH  / 2,
                    y = SCREEN_HEIGHT / 2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        updatable.update(dt=dt)
        for item in drawable:
            item.draw(screen=screen)
        # player.update(dt=dt)
        # player.draw(screen = screen)


        pygame.display.flip()
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
