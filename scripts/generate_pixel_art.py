#!/usr/bin/env python3
"""Generate escrow vault pixel art (1254x1254)."""
from PIL import Image

W = 1254
img = Image.new("RGB", (W, W), "#1a1a2e")
pix = img.load()

# Helper: draw a filled rectangle
def rect(x1, y1, x2, y2, color):
    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if 0 <= x < W and 0 <= y < W:
                pix[x, y] = color

# Helper: draw an outlined rectangle
def outline(x1, y1, x2, y2, color, thickness=2):
    for t in range(thickness):
        rect(x1 - t, y1 - t, x2 + t, y1 - t, color)  # top
        rect(x1 - t, y2 + t, x2 + t, y2 + t, color)  # bottom
        rect(x1 - t, y1 - t, x1 - t, y2 + t, color)  # left
        rect(x2 + t, y1 - t, x2 + t, y2 + t, color)  # right

# === Background ===
# Floor
rect(0, 1000, W - 1, W - 1, "#2d2d44")

# === Vault / Safe (center) ===
vx1, vy1, vx2, vy2 = 377, 350, 877, 950
rect(vx1, vy1, vx2, vy2, "#5c5c8a")  # vault body
outline(vx1, vy1, vx2, vy2, "#8a8ac8", 4)

# Vault door
dx1, dy1, dx2, dy2 = 477, 430, 777, 870
rect(dx1, dy1, dx2, dy2, "#3d3d6b")
outline(dx1, dy1, dx2, dy2, "#8a8ac8", 3)

# Door handle (circle approximation)
cx, cy = 700, 650
for r in range(30, 50):
    for angle in range(0, 360):
        import math
        x = int(cx + r * math.cos(math.radians(angle)))
        y = int(cy + r * math.sin(math.radians(angle)))
        if 0 <= x < W and 0 <= y < W:
            pix[x, y] = "#ffd700"

# Dial / combination lock
dcx, dcy = 600, 550
for r in range(20, 40):
    for angle in range(0, 360):
        x = int(dcx + r * math.cos(math.radians(angle)))
        y = int(dcy + r * math.sin(math.radians(angle)))
        if 0 <= x < W and 0 <= y < W:
            pix[x, y] = "#ff6347"

# Vault hinges
for hy in [450, 850]:
    for hx in [490, 765]:
        rect(hx, hy, hx + 15, hy + 15, "#b0b0d0")

# === Code / Document handoff (left side) ===
# Document stack
rect(80, 550, 280, 780, "#f5f5dc")
rect(85, 555, 195, 695, "#ffffff")
rect(210, 555, 275, 695, "#ffffff")
outline(80, 550, 280, 780, "#8a8ac8", 2)

# Code lines on documents
for dy in [580, 620, 660, 700]:
    rect(100, dy, 180, dy + 8, "#2ecc71")
    rect(200, dy, 260, dy + 8, "#3498db")

# Small code icon / brackets on top
rect(150, 520, 170, 540, "#ffd700")
rect(130, 525, 150, 535, "#ffd700")
rect(170, 525, 190, 535, "#ffd700")

# === Shield / Trust icon (right side) ===
# Shield base
sx1, sy1, sx2, sy2 = 970, 470, 1170, 750
rect(sx1, sy1, sx2, sy2, "#2ecc71")
# Shield top (triangle-like)
for x in range(sx1 + 20, sx2 - 20):
    top_y = sy1 - 10 + (abs(x - (sx1 + sx2) // 2) // 5)
    rect(x, top_y, x, sy1 - 1, "#2ecc71")
outline(sx1, sy1 - 10, sx2, sy2, "#27ae60", 3)

# Checkmark
rect(1040, 590, 1090, 640, "#ffffff")
rect(1020, 620, 1039, 640, "#ffffff")
rect(1040, 640, 1080, 659, "#ffffff")

# === Stars / sparkles ===
stars = [(100, 200), (500, 150), (900, 180), (300, 100), (750, 120), (1100, 250)]
for sx, sy in stars:
    for dx, dy in [(0,0), (8,0), (-8,0), (0,8), (0,-8)]:
        rect(sx+dx, sy+dy, sx+dx+4, sy+dy+4, "#ffd700")

# === Arrow connecting document to vault ===
ax1, ay1, ax2, ay2 = 280, 650, 377, 650
for x in range(ax1, ax2):
    for y in range(ay1 - 3, ay2 + 4):
        if 0 <= x < W and 0 <= y < W:
            r, g, b, *_ = pix[x, y]
            r = min(255, r + 100)
            g = min(255, g + 100)
            b = min(255, b + 100)
            pix[x, y] = (r, g, b)
# Arrow head
for dx in range(-15, 0):
    for dy in range(-8 + abs(dx) // 2, 8 - abs(dx) // 2):
        if 0 <= ax2 + dx < W and 0 <= ay1 + dy < W:
            pix[ax2 + dx, ay1 + dy] = "#ffd700"

# === Save ===
dirpath = "/home/shenhua/bug-bounty/assets/pixel-art"
import os
os.makedirs(dirpath, exist_ok=True)
img.save(f"{dirpath}/escrow-vault-pixel-art.png")
print(f"Saved {dirpath}/escrow-vault-pixel-art.png ({img.size[0]}x{img.size[1]})")
