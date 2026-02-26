from circleshape import CircleShape
import pygame
import constants as const

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, const.PLAYER_RADIUS)
        self.rotation = 0

    def triangle(self):
        direction = pygame.Vector2(0,1)
        forward = direction.rotate(self.rotation)
        right = direction.rotate(self.rotation +90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward *self.radius - right
        c = self.position - forward *self.radius + right
        return [a, b, c]

    def draw(self, screen) :
        pygame.draw.polygon(screen, "white", self.triangle(), const.LINE_WIDTH)

    

