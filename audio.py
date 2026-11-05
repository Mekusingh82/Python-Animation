import pygame
import sys
import time

# 1. Pygame Init
pygame.init()
pygame.mixer.init()

# Screen Configuration
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Song with Typing Text Animation")

# Colors
BLACK = (10, 10, 18)
WHITE = (255, 255, 255)
ACCENT_COLOR = (0, 230, 153)

# Font setup
font = pygame.font.SysFont("Helvetica", 36, bold=True)

# 2. Song & Lyrics Setup
# Apni audio file ka path yahan dein:
SONG_PATH = "song.mp3"  

# Lyrics list with timestamps (Time in seconds, Text)
# Apne song ke hisab se timing aur text change kar sakte hain
LYRICS = [
    (1.0, "Welcome to the music experience..."),
    (5.0, "Pehli baar jab dekha tumhein..."),
    (9.0, "Dil ne kaha bas yahi hai woh..."),
    (13.0, "Har pal saath nibhana hai..."),
    (17.0, "Thank you for listening!")
]

def load_and_play_music():
    try:
        pygame.mixer.music.load(SONG_PATH)
        pygame.mixer.music.play()
    except Exception as e:
        print(f"Error loading song: {e}")
        print("Kripya jaanch lein ki 'song.mp3' sahi folder me hai.")

# Play music
load_and_play_music()

clock = pygame.time.Clock()
start_time = time.time()

# Main Loop
running = True
current_line_idx = 0
displayed_text = ""
char_index = 0
last_char_time = 0

while running:
    current_time = time.time() - start_time

    # Pygame events handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Check lyrics timeline
    if current_line_idx < len(LYRICS):
        time_stamp, line_text = LYRICS[current_line_idx]

        # Jab song ki timing line se match ho:
        if current_time >= time_stamp:
            # Typewriter Effect (Har 0.05 sec me ek letter type hoga)
            if char_index < len(line_text):
                if time.time() - last_char_time > 0.05:  # Typing speed control
                    displayed_text += line_text[char_index]
                    char_index += 1
                    last_char_time = time.time()
            else:
                # Next line ki taiyari
                if current_line_idx + 1 < len(LYRICS):
                    next_time, _ = LYRICS[current_line_idx + 1]
                    if current_time >= next_time:
                        current_line_idx += 1
                        displayed_text = ""
                        char_index = 0

    # UI Rendering
    screen.fill(BLACK)

    # Render typed text on screen
    if displayed_text:
        text_surface = font.render(displayed_text, True, ACCENT_COLOR)
        text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text_surface, text_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()