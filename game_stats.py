"""
Name: Alien Invasion
Author: Jordan Betz
Description: Arcade style bullet hell video game
Date: 4/15/2026
"""
class GameStats():
    """Contains volatile stats
    """
    def __init__(self, ship_limit):
        self.ships_left = ship_limit