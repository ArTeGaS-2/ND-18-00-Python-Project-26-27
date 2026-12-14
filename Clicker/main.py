import pygame
import sys
import random
import settings as sett
from game import Game

def main():
    game = Game()

    while sett.running:
        game.event_handler(game.main_button[1])
        game.screen.blit(game.background[0], game.background[1])
        game.screen.blit(game.main_button[0], game.main_button[1])
        pygame.display.flip()
        game.clock.tick(sett.FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
