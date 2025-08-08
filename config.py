import pygame
import components


wid_width = 550
wid_height = 720

window = pygame.display.set_mode((wid_width, wid_height))
ground = components.Ground(wid_width)
pipes = []
