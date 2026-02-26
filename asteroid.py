from circleshape import CircleShape
import pygame
import constants as const
from logger import log_event
import random



class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y, radius)

    def split(self):
        self.kill()
        if self.radius < const.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        pos_angle = self.velocity.rotate(angle)
        neg_angle = self.velocity.rotate(-angle)
        new_radius = self.radius - const.ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = pos_angle * 1.2
        a2.velocity = neg_angle * 1.2

        
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, const.LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity *dt)
