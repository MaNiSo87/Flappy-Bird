import pygame
import random
import player


player = player.Player()


class Ground:
    ground_level = 500
    def __init__(self, win_width):
        self.x, self.y = 0, self.ground_level
        self.rect = pygame.Rect(self.x, self.y, win_width, 16)

    def draw(self, win):
        pygame.draw.rect(win, (255, 255, 255), self.rect)


class Pipes:
    width = 16
    opening = 125
    def __init__(self, win_width):
        self.x = win_width
        self.bottom_height = random.randint(10,300)
        self.top_height = Ground.ground_level - self.bottom_height - self.opening
        self.bottom_rect, self.top_rect = pygame.Rect(0,0,0,0), pygame.Rect(0,0,0,0)
        self.passed = False
        self.off_screen = False

    def draw(self, window):
        self.bottom_rect = pygame.Rect(self.x, Ground.ground_level - self.bottom_height, self.width, self.bottom_height)
        pygame.draw.rect(window, (255,255,255), self.bottom_rect)

        self.top_rect = pygame.Rect(self.x, 0, self.width, self.top_height)
        pygame.draw.rect(window, (255,255,255), self.top_rect)

    def update(self, reward):
        self.x -= 1
        if (self.x+8) - (player.x+10) <= 0 and not self.passed: 
            self.passed = True
            reward += 1
        if self.x <= -self.width:
            self.off_screen = True
        return reward
    