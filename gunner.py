"""
Name: Alien Invasion
Author: Jordan Betz
Description: Arcade style bullet hell video game
Date: 4/15/2026
"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING
from random import random

if TYPE_CHECKING:
    from alien_fleet import AlienFleet

class Gunner(Sprite):
    """Stores functions about gunners

    Args:
        Sprite (class): Used for collisions 
    """
    def __init__(self, fleet: 'AlienFleet', x: int, y: int) -> None:
        super().__init__()
        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings
        
        #Image creation
        self.image = pygame.image.load(self.settings.gunner_file)
        self.image = pygame.transform.scale(self.image,
            (self.settings.alien_w,self.settings.alien_h)
            )
        
        #Boundaries and Location creation
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.x = int(self.rect.x)
        self.y = int(self.rect.y)
        
        self.shoot_chance = self.settings.gunner_shoot_chance
        
    def update(self):
        """Moves the gunner
        """
        self._shoot()
        
        temp_speed = self.settings.fleet_speed
        
        self.x += temp_speed * self.fleet.fleet_direction
        self.rect.x = self.x
        self.rect.y = self.y
        
    def check_edges(self):
        """Checks if a gunner hits an edge

        Returns:
            bool: True or False if a gunner goes past the boundaries
        """
        return (self.rect.right > self.boundaries.right or self.rect.left <= self.boundaries.left)
        
    def draw_alien(self):
        """Draws the gunner
        """
        self.screen.blit(self.image,self.rect)
        
    def _shoot(self):
        """Makes the gunner shoot a bullet if it hits an odd
        """
        temp_roll = random()
        if temp_roll <= self.shoot_chance:
            self.fleet.alien_arsenal.fire_gunner_bullet(self)