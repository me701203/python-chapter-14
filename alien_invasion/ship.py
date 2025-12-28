from pathlib import Path
import pygame

class Ship:
    # Determine absolute path from relative path.
    image_path = Path(__file__).parent / "images/ship.bmp"

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_Rect = ai_game.screen.get_rect()

        self.image = pygame.image.load(self.image_path)
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_Rect.midbottom

        # Store a float for the ship's exact horizontal position.
        self.x = float(self.rect.x)

        # Movement flags; start with a ship that's not moving.
        self.moving_right = False
        self.moving_left = False 
    
    def update(self):
            """Update the ship's position based on movement flags."""
            # Update the ship's x value, not the rect.
            if self.moving_right and self.rect.right < self.screen_Rect.right:
                self.x += self.settings.ship_speed
            
            if self.moving_left and self.rect.left > 0:
                self.x -= self.settings.ship_speed

            # Update rect object from self.x.
            self.rect.x = self.x
            
    def center_ship(self):
        """Center the ship on the screen."""
        self.rect.midbottom = self.screen_Rect.midbottom
        self.x = float(self.rect.x)

    def blitme(self):
        self.screen.blit(self.image, self.rect)