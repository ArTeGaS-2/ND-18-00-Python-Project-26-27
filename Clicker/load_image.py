import pygame

class Image:
    def __init__(self):
        self.img = pygame.image.load(path).convert_alpha()
        # Зміна розміру
        self.img = pygame.transform.scale(self.img,(200, 200))
        # Розміщення
        self.rect = self.img.get_rect(center=(width, height))
    