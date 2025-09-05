import pygame,pyautogui,random
#pygame.init()
pygame.font.init()
pygame.mixer.init()
WIDTH,HEIGHT=pyautogui.size()

warzone=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Naruto")
class Player(pygame.sprite.Sprite):
    