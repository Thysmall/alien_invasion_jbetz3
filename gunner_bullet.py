"""
Name: Alien Invasion
Author: Jordan Betz
Description: Arcade style bullet hell video game
Date: 4/15/2026
"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from gunner import Gunner

class GunnerBullet(Sprite):
    """Stores functions about bullets from gunner aliens

    Args:
        Sprite (class): Used for collisions 
    """
    def __init__(self, game: 'AlienInvasion', gunner: 'Gunner') -> None:
        super().__init__()
        self.game = game
        self.screen = game.screen
        self.settings = game.settings
        self.gunner = gunner
        
        #Image creation
        self.image = pygame.image.load(self.settings.gunner_bullet_file)
        self.image = pygame.transform.scale(self.image,
            (self.settings.gunner_bullet_w,self.settings.gunner_bullet_h)
            )
        self.image = pygame.transform.flip(self.image, False, True)
        
        #Boundaries and Location creation
        self.rect = self.image.get_rect()
        self.rect.midtop = gunner.rect.midtop
        self.y = int(self.rect.y)
        
    def update(self):
        """Moves the gunner bullet
        """
        self.y += self.settings.gunner_bullet_speed
        self.rect.y = self.y
        
    def draw_gunner_bullet(self):
        """Draws the gunner bullet
        """
        self.screen.blit(self.image,self.rect)