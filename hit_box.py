"""
Name: Alien Invasion
Author: Jordan Betz
Description: Arcade style bullet hell video game
Date: 4/15/2026
"""
import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class HitBox:
    """Stores functions for the Ship
    """
    
    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.ship = game.ship
        
        
        #Image creation
        self.image = pygame.image.load(self.settings.hit_box_file)
        self.image = pygame.transform.scale(self.image,
            (self.settings.hit_box_w,self.settings.hit_box_h)
            )
        
        #Boundary and location creation
        self.rect = self.image.get_rect()
        self.rect.center = self.ship.rect.center

        
    def _center_hit_box(self):
        """Centers the ship on the screen
        """
        self.rect.center = self.ship.rect.center
        
    def update(self):
        """Runs update functions for the ship
        """
        # Update position of the ship
        self.rect.center = self.ship.rect.center 
    
    def draw(self):
        """Draws the hit box on the screen
        """
        if self.ship.moving_slow:
            self.screen.blit(self.image,self.rect)

    def check_collisions(self, other_group):
        """Checks if the hit box collided with a passed in group

        Args:
            other_group (Group): A passed in group of sprites

        Returns:
            bool: True or false if it has collided or not
        """
        if pygame.sprite.spritecollideany(self, other_group): # type: ignore
            self.ship._center_ship()
            self._center_hit_box()
            return True
        return False