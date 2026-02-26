from circleshape import CircleShape
import pygame
import constants as const
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, const.PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    def triangle(self):
        direction = pygame.Vector2(0,1)
        forward = direction.rotate(self.rotation)
        right = direction.rotate(self.rotation +90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward *self.radius - right
        c = self.position - forward *self.radius + right
        return [a, b, c]

    def rotate(self, dt):
        self.rotation += const.PLAYER_TURN_SPEED * dt
    
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * const.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shot_cooldown > 0:
            return
        shot = Shot(self.position.x, self.position.y, const.SHOT_RADIUS)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * const.PLAYER_SHOOT_SPEED
        self.shot_cooldown = const.PLAYER_SHOOT_COOLDOWN
    
    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        self.shot_cooldown -= dt
            
    def draw(self, screen) :
        pygame.draw.polygon(screen, "white", self.triangle(), const.LINE_WIDTH)