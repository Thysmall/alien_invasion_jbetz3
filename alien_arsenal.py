"""
Name: Alien Invasion
Author: Jordan Betz
Description: Arcade style gunner_bullet hell video game
Date: 4/15/2026
"""
import pygame
from typing import TYPE_CHECKING
from gunner_bullet import GunnerBullet

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from gunner import Gunner
    

class AlienArsenal:
    """Stores funcitons for managing the aliens bullets
    """
    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = game.settings
        self.alien_arsenal = pygame.sprite.Group()
        
    def update_alien_arsenal(self):
        """Runs update functions for the alien arsenal
        """
        self.alien_arsenal.update()
        self._remove_gunner_bullets_offscreen()
        
    def _remove_gunner_bullets_offscreen(self):
        """Removes the gunner_bullets if they fly off screen
        """
        for gunner_bullet in self.alien_arsenal.copy():
            if gunner_bullet.rect.top >= self.settings.screen_h:
                self.alien_arsenal.remove(gunner_bullet)
        
    def draw(self):
        """Draws each of the gunner_bullets to the screen
        """
        for gunner_bullet in self.alien_arsenal:
            gunner_bullet.draw_gunner_bullet()
            
    def fire_gunner_bullet(self, gunner: 'Gunner'):
        """Shoots a gunner bullet
        """
        
        new_gunner_bullet = GunnerBullet(self.game, gunner)
        self.alien_arsenal.add(new_gunner_bullet)
            