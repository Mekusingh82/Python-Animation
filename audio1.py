import os
import pygame
import sys
import time

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Song with Typing Text Animation")

BLACK = (10, 10, 18)
ACCENT_COLOR = (0, 230, 153)
font = pygame.font.SysFont("Helvetica", 36, bold=True)

# Apni song file ka naam yahan likhein
SONG_PATH = "song.mp3"  

LYRICS = [
    (1.0, "Welcome to the music experience..."),
    (5.0, "Pehli baar jab dekha tumhein..."),
    (9.0, "Dil ne kaha bas yahi hai woh..."),
    (13.0, "Har pal saath nibhana hai..."),
    (17.0, "Thank you for listening!")
]

def load_and_play_music():
    if not os.path.exists(SONG_PATH):
        print(f"[Error]: '{SONG_PATH}' file nahi mili! Kripya check karein ki file usi folder me hai.")
        return False
    try:
        pygame.mixer.music.load(SONG_PATH)
        pygame.mixer.music.play()
        return True
    except Exception as e:
        print(f"Error loading song: {e}")
        return False

music_started = load_and_play_music()

clock = pygame.time.Clock()
start_time = time.time()

running = True
current_line_idx = 0
displayed_text = ""
char_index = 0
last_char_time = 0

while running:
    current_time = time.time() - start_time

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if current_line_idx < len(LYRICS):
        time_stamp, line_text = LYRICS[current_line_idx]
        if current_time >= time_stamp:
            if char_index < len(line_text):
                if time.time() - last_char_time > 0.05:
                    displayed_text += line_text[char_index]
                    char_index += 1
                    last_char_time = time.time()
            else:
                if current_line_idx + 1 < len(LYRICS):
                    next_time, _ = LYRICS[current_line_idx + 1]
                    if current_time >= next_time:
                        current_line_idx += 1
                        displayed_text = ""
                        char_index = 0

    screen.fill(BLACK)

    if displayed_text:
        text_surface = font.render(displayed_text, True, ACCENT_COLOR)
        text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text_surface, text_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()