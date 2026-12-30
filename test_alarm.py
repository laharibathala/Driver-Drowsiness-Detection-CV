import pygame
import time

pygame.mixer.init()
pygame.mixer.music.load("alarm.wav")
pygame.mixer.music.play()

print("Testing alarm sound...")

while pygame.mixer.music.get_busy():
    time.sleep(0.1)

pygame.quit()