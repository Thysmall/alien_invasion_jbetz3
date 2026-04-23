import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class TextBox:
    
    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = self.game.settings
        self.screen = self.game.screen
        self.font = pygame.font.Font(self.settings.font_file, 24)
        self.instructions = self.font.render(("Move with arrow keys, shoot"+
           " with spacebar, shift to slow"), True, (255,255,255), None)
        self.rect = self.instructions.get_rect()
        self.rect.centerx = self.screen.get_rect().centerx
        self.rect.centery = self.screen.get_rect().centery + 100
        
    def draw(self):
        self.screen.blit(self.instructions, self.rect)