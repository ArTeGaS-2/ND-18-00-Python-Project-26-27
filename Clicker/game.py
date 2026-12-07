import pygame
import sys
import random
import Clicker.settings as sett

class Game:
    def __init__(self):
        pygame.init() # Ініціалізація
        pygame.display.set_caption("Супер пупер мега клікер 1337 2026 ULTRA PRO") # Заголовок
        self.screen = pygame.display.set_mode((sett.WIDTH, sett.HEIGHT)) # Встановлюємо ширину, висоту і потенційно інше
        self.clock = pygame.time.Clock() # екземпляр годинника
    
        # Шрифт
        self.font = pygame.font.SysFont("arial", 36) # Системний шрифт, його розмір
    