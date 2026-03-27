import pygame
import random

GRAVITY = 1
JUMP_STRENGTH = -15
GROUND_Y = 300


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 40

        self.velocity_y = 0
        self.on_ground = True

    def update(self):
        # Gravidade
        self.velocity_y += GRAVITY
        self.y += self.velocity_y

        # Chão
        if self.y >= GROUND_Y:
            self.y = GROUND_Y
            self.velocity_y = 0
            self.on_ground = True

    def jump(self):
        if self.on_ground:
            self.velocity_y = JUMP_STRENGTH
            self.on_ground = False

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            (255, 255, 255),
            (self.x, self.y, self.width, self.height),
        )

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def collides(self, obstacle):
        return self.get_rect().colliderect(obstacle.get_rect())

    def reset(self):
        self.y = GROUND_Y
        self.velocity_y = 0
        self.on_ground = True


class Obstacle:
    def __init__(self, x, y, height):
        self.x = x
        self.y = y
        self.width = 20
        self.height = height
        self.speed = 6

        self.passed = False

    def update(self):
        self.x -= self.speed

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            (255, 0, 0),
            (self.x, self.y - self.height, self.width, self.height),
        )

    def get_rect(self):
        return pygame.Rect(self.x, self.y - self.height, self.width, self.height)


def spawn_obstacle(screen_width, ground_y):
    height = random.choice([30, 50])  # pequeno ou grande
    return Obstacle(screen_width, ground_y, height)