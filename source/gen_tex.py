"""Tileable PBR-ish textures (colour + normal) for Bloodmoon Hunt, made with numpy FFT noise.
Every texture tiles perfectly because the noise is generated in frequency space."""
import numpy as np, cv2, os
rng = np.random.default_rng(7)
OUT = 'assets/'
N = 512

def fbm(n=N, beta=2.0, ax=1.0, ay=1.0, seed=None):
    r = np.random.default_rng(seed) if seed is not None else rng
    w = r.standard_normal((n, n))
    F = np.fft.fft2(w)
    fx = np.fft.fftfreq(n)[None, :] * ax; fy = np.fft.fftfreq(n)[:, None] * ay
    f = np.sqrt(fx * fx + fy * fy); f[0, 0] = 1
    h = np.real(np.fft.ifft2(F / f ** (beta / 2)))
    h -= h.min(); h /= h.max(); return h

def worley(n=N, pts=40, seed=1):
    r = np.random.default_rng(seed); P = r.random((pts, 2)) * n
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    d1 = np.full((n, n), 1e9, np.float32); d2 = d1.copy()
    for px, py in P:
        dx = np.abs(xx - px); dx = np.minimum(dx, n - dx)
        dy = np.abs(yy - py); dy = np.minimum(dy, n - dy)
        d = np.sqrt(dx * dx + dy * dy)
        d2 = np.where(d < d1, d1, np.minimum(d2, d)); d1 = np.minimum(d1, d)
    return d1, d2

def ramp(h, c0, c1):
    h = np.clip(h, 0, 1)[..., None]
    return np.array(c0)[None, None] * (1 - h) + np.array(c1)[None, None] * h

def normal(h, strength):
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * strength
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * strength
    n = np.dstack([-gx, gy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return (n * .5 + .5)

def save(name, col, h, strength):
    c = np.clip(col, 0, 1) ** (1 / 2.2) * 255   # col given in linear-ish, stored sRGB
    cv2.imwrite(OUT + name + '_c.jpg', cv2.cvtColor(c.astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    nm = normal(h, strength) * 255
    cv2.imwrite(OUT + name + '_n.jpg', cv2.cvtColor(nm.astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])

# stone: cobbled blocks from Worley cells, chipped edges, moss in cracks
d1, d2 = worley(pts=34, seed=3); edge = np.clip((d2 - d1) / 9, 0, 1)
g = fbm(beta=2.2, seed=4); fine = fbm(beta=1.2, seed=5)
h = edge ** .6 * .7 + g * .2 + fine * .1
moss = np.clip((fbm(beta=2.5, seed=6) - .55) * 4, 0, 1) * (1 - edge)
col = ramp(g * .6 + fine * .4, (.09, .09, .1), (.32, .31, .3)) * (.35 + .65 * edge[..., None] ** .4)
col = col * (1 - moss[..., None] * .7) + np.array((.05, .08, .03)) * moss[..., None] * .7
save('t_stone', col, h, 5)

# plaster: lime wash with damp stains, grime at the bottom of the tile is avoided (must tile)
g = fbm(beta=2.6, seed=8); fine = fbm(beta=1.0, seed=9); st = fbm(beta=3.0, seed=10)
h = g * .3 + fine * .7
col = ramp(g * .5 + fine * .2 + .3, (.34, .3, .24), (.62, .56, .46)) * (1 - np.clip(st - .55, 0, 1)[..., None] * 1.2)
save('t_plaster', col, h, 2.5)

# wood: long grain along y
g = fbm(beta=2.4, ax=12, ay=.6, seed=11); k = fbm(beta=2.0, ax=3, ay=.3, seed=12)
h = g * .8 + k * .2
col = ramp(g * .7 + k * .3, (.035, .022, .014), (.16, .1, .06))
save('t_wood', col, h, 4)

# thatch: straw strands
g = fbm(beta=1.6, ax=20, ay=.8, seed=13); clump = fbm(beta=2.6, seed=14)
h = g * .75 + clump * .25
col = ramp(g * .7 + clump * .3, (.08, .055, .025), (.36, .27, .13))
save('t_thatch', col, h, 6)

# bark: vertical deep furrows
g = fbm(beta=2.0, ax=8, ay=.5, seed=15); h = g ** 1.6
col = ramp(g, (.02, .016, .012), (.12, .1, .08))
save('t_bark', col, h, 7)

# ground detail: neutral (vertex colours tint it), pebbles + grass blades + mud
g = fbm(beta=2.2, seed=16); fine = fbm(beta=1.1, seed=17)
p1, p2 = worley(pts=160, seed=18); peb = np.clip(1 - p1 / 5, 0, 1) * (fbm(beta=2, seed=19) > .55)
blades = fbm(beta=1.4, ax=1, ay=14, seed=20)
h = g * .35 + fine * .25 + peb * .4 + blades * .15
lum = .45 + (g - .5) * .35 + (fine - .5) * .25 + peb * .25 + (blades - .5) * .15
col = np.dstack([lum, lum * .97, lum * .92])
save('t_ground', col, h, 3)

# moon: equirect craters, red
W, H = 1024, 512
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
m = cv2.resize(fbm(beta=2.4, seed=21), (W, H)) * .6 + cv2.resize(fbm(beta=1.4, seed=22), (W, H)) * .4
r = np.random.default_rng(23)
for i in range(140):
    cx, cy, rad = r.random() * W, H * (.15 + .7 * r.random()), r.random() ** 2 * 40 + 4
    dx = np.minimum(np.abs(xx - cx), W - np.abs(xx - cx)); d = np.sqrt(dx * dx + (yy - cy) ** 2) / rad
    m -= np.exp(-d * d * 2) * .18 * (d < 1.3); m += np.exp(-(d - 1) ** 2 * 30) * .1
m = (m - m.min()) / (m.max() - m.min())
col = ramp(m, (.38, .03, .015), (1.0, .32, .14))
c = np.clip(col, 0, 1) ** (1 / 2.2) * 255
cv2.imwrite(OUT + 't_moon_c.jpg', cv2.cvtColor(c.astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
print('ok', sorted(f for f in os.listdir(OUT) if f.startswith('t_')))
