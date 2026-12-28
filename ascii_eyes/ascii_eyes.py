"""Plays the ASCII eyes live on your screen, ready to film with a phone.
pip install pygame opencv-python numpy
python play_eyes.py        SPACE = start / replay    F = fullscreen    ESC = quit
"""
import cv2
import numpy as np
import pygame

# ---------- SETTINGS ----------
PHOTO = "eyes.jpg"
CROP = (225, 60, 985, 450)       # left, top, right, bottom of the photo
COLS = 130                       # characters per row
BG = (5, 5, 20)                  # dark navy
INK = (240, 220, 205)            # warm characters
INTRO = 5.0                      # seconds for the draw-in effect
RAMP = " .:-=+*ox%#@"            # dark -> bright
# ------------------------------


def ascii_grid():
    img = cv2.imread(PHOTO, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise SystemExit(f"Put {PHOTO} in the folder you run this from.")
    x0, y0, x1, y1 = CROP
    img = img[y0:y1, x0:x1]
    rows = int(COLS * img.shape[0] / img.shape[1] * 1.1 / 1.6)
    img = cv2.bilateralFilter(img, 9, 30, 7)
    img = cv2.addWeighted(img, 1.5, cv2.GaussianBlur(img, (0, 0), 6), -0.5, 0)
    small = cv2.resize(img, (COLS, rows), interpolation=cv2.INTER_AREA).astype(float)
    lo, hi = np.percentile(small, (3, 99))
    g = np.clip((small - lo) / max(hi - lo, 1), 0, 1) ** 1.15
    return (1 + g * (len(RAMP) - 2)).round().astype(int)


def layout(screen, grid):
    """Size the characters to fit whatever window we have."""
    sw, sh = screen.get_size()
    rows = grid.shape[0]
    cw = min(sw / COLS, sh / (rows * 1.6))
    ch = cw * 1.6
    font = pygame.font.SysFont("consolas,menlo,dejavusansmono", 48)
    glyphs = []
    for c in RAMP:
        tile = pygame.Surface((32, 51), pygame.SRCALPHA)
        g = font.render(c, True, INK)
        tile.blit(g, g.get_rect(center=(16, 26)))
        glyphs.append(pygame.transform.smoothscale(tile, (int(cw) + 1, int(ch) + 1)))
    left, top = (sw - cw * COLS) / 2, (sh - ch * rows) / 2
    cells = [[(int(left + x * cw), int(top + y * ch)) for x in range(COLS)]
             for y in range(rows)]
    return glyphs, cells


def main():
    pygame.init()
    grid = ascii_grid()
    screen = pygame.display.set_mode((1100, 700), pygame.RESIZABLE)
    pygame.display.set_caption("ASCII Eyes")
    glyphs, cells = layout(screen, grid)
    appear = np.random.default_rng(7).random(grid.shape)
    clock = pygame.time.Clock()
    start = pygame.time.get_ticks() + 3000   # starts by itself after 3 seconds                     # nothing shows until you press SPACE
    full = False

    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
                pygame.quit()
                return
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                start = pygame.time.get_ticks()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_f:
                full = not full
                if full:
                    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                else:
                    screen = pygame.display.set_mode((1100, 700), pygame.RESIZABLE)
                pygame.mouse.set_visible(not full)
                glyphs, cells = layout(screen, grid)
            if e.type == pygame.VIDEORESIZE:
                screen = pygame.display.get_surface()
                glyphs, cells = layout(screen, grid)

        screen.fill(BG)
        if start is not None:
            progress = (pygame.time.get_ticks() - start) / 1000 / INTRO
            screen.blits([(glyphs[grid[y, x]], cells[y][x])
                          for y, x in np.argwhere(appear <= progress)], False)
        pygame.display.flip()
        clock.tick(30)


if __name__ == "__main__":
    main()