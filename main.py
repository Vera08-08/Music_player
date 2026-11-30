
import pygame
import time

pygame.init()
pygame.mixer.init()

pygame.mixer.music.load("music/song.mp3")
pygame.mixer.music.set_volume(1.0)

# Play music
pygame.mixer.music.play()

print("Music started!")

time.sleep(5)

# Pause music
pygame.mixer.music.pause()
print("Music paused!")

time.sleep(3)

# Resume music
pygame.mixer.music.unpause()
print("Music resumed!")

time.sleep(5)

# Stop music
pygame.mixer.music.stop()
print("Music stopped!")

pygame.quit()
