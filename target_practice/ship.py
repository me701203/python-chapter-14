from pathlib import Path
import pygame

class Ship:
    # Determine absolute path from relative path.
    image_path = Path(__file__).parent / "images/ship.bmp"

    def __init__(self, tp_game):
        self.screen = tp_game.screen
        self.settings = tp_game.settings
        self.screen_Rect = tp_game.screen.get_rect()

        self.image = pygame.image.load(self.image_path)
        self.rect = self.image.get_rect()

        self.rect.midleft = self.screen_Rect.midleft

        # Store a float for the ship's exact vertical position.
        self.y = float(self.rect.y)

        # Movement flags; start with a ship that's not moving.
        self.moving_up = False
        self.moving_down = False 
    
    def update(self):
            """Update the ship's position based on movement flags."""
            # Update the ship's y value, not the rect.
            if self.moving_down and self.rect.bottom < self.screen_Rect.bottom:
                self.y += self.settings.ship_speed
            
            if self.moving_up and self.rect.top > 0:
                self.y -= self.settings.ship_speed

            # Update rect object from self.y.
            self.rect.y = self.y
    
    def center_ship(self):
        """Center the ship on the screen."""
        self.rect.midleft = self.screen_Rect.midleft
        self.y = float(self.rect.y)

    def blitme(self):
        self.screen.blit(self.image, self.rect)