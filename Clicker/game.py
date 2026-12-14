import pygame
import sys
import random
import settings as sett
from pathlib import Path

class Game:
    def __init__(self):
        pygame.init() # Ініціалізація
        pygame.display.set_caption("Супер пупер мега клікер 1337 2026 ULTRA PRO") # Заголовок
        self.screen = pygame.display.set_mode((sett.WIDTH, sett.HEIGHT)) # Встановлюємо ширину, висоту і потенційно інше
        self.clock = pygame.time.Clock() # екземпляр годинника
    
        # Шрифт
        self.font = pygame.font.SysFont("arial", 36) # Системний шрифт, його розмір

        # Зображення
        self.main_button = self.load_image(
            "UI/button.png", 200, 200, sett.WIDTH, sett.HEIGHT)
        self.background = self.load_image(
            "UI/background.png", sett.WIDTH, sett.HEIGHT, sett.WIDTH, sett.HEIGHT)

    def load_image(self, path,              # Шлях
                   width_size, height_size, # Розмір
                   width_pos, height_pos):  # Позиція
       
        # Завантаження за шляхом
        img = pygame.image.load(path).convert_alpha()
        # Зміна розміру
        img = pygame.transform.scale(img, (width_size, height_size))
        # Розміщення
        rect = img.get_rect(center=(width_pos / 2, height_pos / 2))
        return img, rect

    def event_handler(self, click_button_image_rect):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sett.running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if click_button_image_rect.collidepoint(event.pos):
                    sett.clicks += 1
                    #button_pos_x = random.randint(0, WIDTH)
                    #button_pos_y = random.randint(0, HEIGHT)
                    # Розміщення
                    #button_rect = button_img.get_rect(
                        #center=(button_pos_x, button_pos_y))
                else:
                    sett.clicks -= 1