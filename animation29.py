"""
Neon Galaxy Animation  -> ek hi video file me output (galaxy.mp4)
Run:  python galaxy_animation.py
Needs: pip install numpy matplotlib   (+ ffmpeg for mp4; warna GIF ban jayegi)
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter, PillowWriter
import shutil

# ---------- Settings ----------
FPS = 30
SECONDS = 12
FRAMES = FPS * SECONDS
N = 1800            # galaxy ke stars
ARMS = 4
rng = np.random.default_rng(7)

# ---------- Galaxy data ----------
r = rng.random(N) ** 0.7 * 10                      # radius
arm = rng.integers(0, ARMS, N)
theta0 = arm * (2 * np.pi / ARMS) + r * 0.55 + rng.normal(0, 0.18, N)
speed = 1.6 / (r + 1.5)                            # andar tez, bahar slow
sizes0 = rng.uniform(4, 40, N)
phase = rng.uniform(0, 2 * np.pi, N)

bg_stars = rng.uniform(-14, 14, (350, 2))
bg_phase = rng.uniform(0, 2 * np.pi, 350)

# ---------- Figure ----------
fig = plt.figure(figsize=(7.2, 7.2), dpi=120, facecolor="#05030f")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_facecolor("#05030f")
ax.set_xlim(-12, 12)
ax.set_ylim(-12, 12)
ax.axis("off")

bg = ax.scatter(bg_stars[:, 0], bg_stars[:, 1], s=3, c="white", alpha=0.5)
glow = ax.scatter([], [], s=1, c=[], cmap="cool", alpha=0.12)   # soft glow layer
stars = ax.scatter([], [], s=1, c=[], cmap="plasma", vmin=0, vmax=10)
core = ax.scatter([0], [0], s=1500, c="#ffd9a0", alpha=0.25)
core2 = ax.scatter([0], [0], s=300, c="#ffffff", alpha=0.8)
rings = [ax.plot([], [], lw=1.5, color="#7df9ff", alpha=0)[0] for _ in range(3)]
title = ax.text(0, 11, "G A L A X Y", color="white", ha="center", va="center",
                fontsize=20, alpha=0.0, family="monospace", weight="bold")

tt = np.linspace(0, 2 * np.pi, 200)


def update(f):
    t = f / FPS
    ang = theta0 + speed * t * 2.2
    # galaxy ko halka sa tilt + breathing zoom
    x = r * np.cos(ang)
    y = r * np.sin(ang) * 0.75
    rot = 0.25 * np.sin(t * 0.4)
    xr = x * np.cos(rot) - y * np.sin(rot)
    yr = x * np.sin(rot) + y * np.cos(rot)
    pts = np.c_[xr, yr]

    twinkle = 0.6 + 0.4 * np.sin(t * 3 + phase)
    stars.set_offsets(pts)
    stars.set_sizes(sizes0 * twinkle * 0.6)
    stars.set_array(10 - r + 2 * np.sin(t + phase))

    glow.set_offsets(pts)
    glow.set_sizes(sizes0 * 6)
    glow.set_array(r)

    # background twinkle
    bg.set_alpha(0.35 + 0.25 * np.sin(t * 2))
    bg.set_sizes(2 + 3 * (0.5 + 0.5 * np.sin(t * 2.5 + bg_phase)))

    # core pulse
    pulse = 1 + 0.25 * np.sin(t * 3)
    core.set_sizes([1500 * pulse])
    core2.set_sizes([300 * pulse])

    # expanding rings
    for i, ln in enumerate(rings):
        p = ((t * 0.25) + i / 3) % 1
        rad = p * 12
        ln.set_data(rad * np.cos(tt), rad * np.sin(tt) * 0.75)
        ln.set_alpha((1 - p) * 0.5)

    # title fade in/out
    a = min(1, t / 2) * min(1, (SECONDS - t) / 2)
    title.set_alpha(max(0, a))
    return stars, glow, bg, core, core2, title, *rings


anim = FuncAnimation(fig, update, frames=FRAMES, blit=False)

# ---------- Single output ----------
if shutil.which("ffmpeg"):
    out = "galaxy.mp4"
    anim.save(out, writer=FFMpegWriter(fps=FPS, bitrate=4000))
else:
    out = "galaxy.gif"
    anim.save(out, writer=PillowWriter(fps=20))
print("Done ->", out)