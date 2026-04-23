"""
Name: Alien Invasion
Author: Jordan Betz
Description: Arcade style bullet hell video game
Date: 4/15/2026
"""
from pathlib import Path
class Settings:
    """Stores settings for all files
    """
    def __init__(self) -> None:
        #Game settings
        self.name: str = 'Alien Invasion'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.bg_file = Path.cwd() / 'Assets' / 'images' / 'Starbasesnow.png'
        self.difficulty_scale = 1.1
        self.scores_file = Path.cwd() / 'Assets' / 'file' / 'scores.json'
        
        #Ship settings
        self.ship_file = Path.cwd() / 'Assets' / 'images' / 'ship2(no bg).png'
        self.ship_w = 30
        self.ship_h = 50
        self.hit_box_file = Path.cwd() / 'Assets' / 'images' / 'hitBox.png'
        self.hit_box_w = 15
        self.hit_box_h = 15

        
        #Bullet settings
        self.bullet_file = Path.cwd() / 'Assets' / 'images' / 'laserBlast.png'
        self.laser_sound = Path.cwd() / 'Assets' / 'sound' / 'laser.mp3'

        
        #Alien settings
        self.alien_file = Path.cwd() / 'Assets' / 'images' / 'enemy_4.png'
        self.gunner_file = Path.cwd() / 'Assets' / 'images' / 'gunner.png'
        self.gunner_bullet_file = Path.cwd() / 'Assets' / 'images' / 'gunner_bullet.png'
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_direction = 1
        self.gunner_shoot_chance = 0.012
        self.gunner_bullet_speed = 3
        self.gunner_bullet_w = 25
        self.gunner_bullet_h = 50
        self.impact_sound = Path.cwd() / 'Assets' / 'sound' / 'impactSound.mp3'
        
        #Button settings
        self.button_w = 200
        self.button_h = 50
        self.button_color = (0,135,50)
        
        #font settings
        self.text_color = (255,255,255)
        self.button_font_size = 48
        self.HUD_font_size = 20
        self.font_file = Path.cwd() /'Assets' / 'Fonts' / 'Silkscreen' / 'Silkscreen-Bold.ttf'
        
    def initialize_dynamic_settings(self):
        """Initializes the variables that are able to change
        """
        self.ship_speed = 5
        self.starting_ship_count = 3      
        
        self.bullet_speed = 7
        self.bullet_w = 25
        self.bullet_h = 80
        self.bullet_ammount = 5 
        
        self.fleet_speed = 2 
        self.fleet_drop_speed = 40
        self.alien_points = 50
        self.gunner_chance = 0.2
        self.gunner_points = 75
        
    def increase_difficulty(self):
        """Increases values to make the game harder
        """
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= (self.difficulty_scale - 0.05)
        self.gunner_chance *= (self.difficulty_scale + 0.03)