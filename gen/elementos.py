# VFX por elemento (Be a slime): cada estilo = 9 quadros 64x64 (desenho 32x32 ampliado 2x)
import math, random, sys
import numpy as np
from PIL import Image
sys.path.insert(0, 'gen')
from vfx import rgba, up, outline, explosion, FIRE, SMOKE, strip

LO, N = 32, 9
C = LO / 2
YY, XX = np.mgrid[0:LO, 0:LO] + 0.5

def P(*hexes): return [rgba(h) for h in hexes]
def blank(): return np.zeros((LO, LO, 4), np.uint8)
def put(a, x, y, col):
    x, y = int(x), int(y)
    if 0 <= x < LO and 0 <= y < LO: a[y, x] = col
def disc(a, x, y, r, col):
    a[np.hypot(XX - x, YY - y) < r] = col
def line(a, x0, y0, x1, y1, col):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(n + 1):
        put(a, round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), col)
def ease(t): return 1 - (1 - t) ** 2
def fin(frames): return [up(Image.fromarray(f)) for f in frames]

# AGUA: coroa de agua (paredinhas com gotas na ponta), coluna no meio, gotas caindo e poça
def splash(pal, seed=1):
    W, L, M, D = pal
    rnd = random.Random(seed)
    drops = [(rnd.uniform(-1, 1), rnd.uniform(0.7, 1.25), rnd.choice([1, 2, 2])) for _ in range(18)]
    spikes = [i / 10 * 6.28 for i in range(10)]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        base = C + 7
        rx = 4 + 10 * ease(t); ry = rx * 0.38
        # poça
        d = np.hypot((XX - C) / rx, (YY - base) / ry)
        if t < 0.9:
            a[d < 1] = M
            a[(d < 0.75) & (d > 0.45)] = L if t < 0.6 else M
            a[(d < 1) & (d > 0.88)] = L
        # coroa: paredinhas na borda que sobem e descem
        h = [0, 6, 9, 8, 6, 3, 1, 0, 0][f]
        for ang in spikes:
            x0, y0 = C + math.cos(ang) * rx, base + math.sin(ang) * ry
            hh = h * (0.7 + 0.3 * math.sin(ang * 3 + 1))
            if hh < 1: continue
            tipx = x0 + math.cos(ang) * hh * 0.35
            line(a, x0, y0, tipx, y0 - hh, L); line(a, x0 + 1, y0, tipx + 1, y0 - hh + 1, M)
            disc(a, tipx, y0 - hh - 0.5, 1.4, W)
        # coluna central
        if 0 < f < 6:
            hc = [0, 9, 13, 11, 7, 3][f]
            for y in range(int(base - hc), int(base)):
                for x in range(int(C - 1.5), int(C + 1.5) + 1): put(a, x, y, L)
                put(a, C - 1, y, W)
            disc(a, C, base - hc, 2.3, W if f < 4 else L)
        # gotas em parabola
        for vx, vy, sz in drops:
            if f == 0: continue
            x = C + vx * 15 * t
            y = base - 2 - (vy * 26 * t - 30 * t * t)
            if y > base + 2: continue
            col = W if t < 0.5 else L
            if sz == 2: disc(a, x, y, 1.4, L); put(a, x - 0.5, y - 0.6, W)
            else: put(a, x, y, col)
        if f == 0:
            disc(a, C, base - 2, 3.5, L); disc(a, C, base - 2, 2, W)
        a = outline(a, D) if f < 8 else a
        out.append(a)
    return fin(out)

# BOLHA: bolhas que estouram em gotinhas
def bubbles(pal, seed=2):
    W, L, M, D = pal
    rnd = random.Random(seed)
    bs = [(rnd.uniform(-9, 9), rnd.uniform(-9, 7), rnd.uniform(2.2, 4.5), rnd.randint(2, 6)) for _ in range(6)]
    out = []
    for f in range(N):
        a = blank()
        for bx, by, r, pop in bs:
            x, y = C + bx, C + by - f * 0.6
            if f < pop:
                rr = r * min(1, (f + 1) / 2)
                d = np.hypot(XX - x, YY - y)
                a[(d < rr) & (d >= rr - 1)] = L
                a[(d < rr - 1) & (d >= rr - 1.6)] = M
                put(a, x - rr * 0.4, y - rr * 0.45, W); put(a, x - rr * 0.4 + 1, y - rr * 0.45, W)
            elif f < pop + 3:
                k = f - pop + 1
                for i in range(6):
                    ang = i / 6 * 6.28
                    put(a, x + math.cos(ang) * (r + k * 2), y + math.sin(ang) * (r + k * 2), W if k == 1 else L)
        out.append(a)
    return fin(out)

# GELO / CRISTAL: estilhacos pontudos voando e girando
def shatter(pal, seed=3):
    W, L, M, D = pal
    rnd = random.Random(seed)
    shards = [(i / 9 * 6.28 + rnd.uniform(-0.2, 0.2), rnd.uniform(9, 15), rnd.uniform(2.5, 4.5), rnd.uniform(-1.5, 1.5)) for i in range(9)]
    specks = [(rnd.uniform(0, 6.28), rnd.uniform(6, 15)) for _ in range(12)]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        if f == 0:
            disc(a, C, C, 4, L); disc(a, C, C, 2.5, W)
            for k in range(4): line(a, C, C, C + math.cos(k * 1.57 + 0.78) * 8, C + math.sin(k * 1.57 + 0.78) * 8, W)
            out.append(outline(a, D)); continue
        if f <= 2:  # cristal central rachando
            r = 5 - f
            pts = [(C, C - r * 1.6), (C + r, C), (C, C + r * 1.6), (C - r, C)]
            m = np.zeros((LO, LO), bool)
            for y in range(LO):
                for x in range(LO):
                    if abs(x + 0.5 - C) / r + abs(y + 0.5 - C) / (r * 1.6) < 1: m[y, x] = True
            a[m] = L; a[m & (XX < C)] = W
            line(a, C - 1, C - r, C + 1, C + r, D)
        for ang, dist, size, spin in shards:
            r = dist * ease(t) + 2
            x, y = C + math.cos(ang) * r, C + math.sin(ang) * r + t * t * 5
            s = size * (1 - t * 0.6)
            rot = ang + spin * t * 3
            ux, uy = math.cos(rot), math.sin(rot)   # eixo comprido
            vx, vy = -uy, ux
            for i in np.linspace(-1, 1, 9):
                w = (1 - abs(i)) * s * 0.45
                for j in np.linspace(-1, 1, 5):
                    px, py = x + ux * i * s + vx * j * w, y + uy * i * s + vy * j * w
                    put(a, px, py, W if j < -0.3 else (L if j < 0.4 else M))
        for ang, sp in specks:
            if t > 0.15:
                r = sp * t * 1.2
                if t < 0.95: put(a, C + math.cos(ang) * r, C + math.sin(ang) * r, W if (f + int(sp)) % 2 else L)
        out.append(outline(a, D) if t < 0.8 else a)
    return fin(out)

# TERRA / AREIA: pedras voando em arco + poeira baixa
def dust(pal, seed=4, rocks=True):
    W, L, M, D = pal
    rnd = random.Random(seed)
    rk = [(rnd.uniform(-1, 1), rnd.uniform(0.7, 1.3), rnd.choice([1, 2, 2])) for _ in range(9)]
    puffs = [(rnd.uniform(-1, 1), rnd.uniform(0.7, 1.1)) for _ in range(7)]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        base = C + 5
        # poeira
        field = np.zeros((LO, LO))
        for px, pr in puffs:
            x = C + px * 12 * ease(t); y = base - 2 - t * 4 - abs(px) * 2
            r = pr * (2 + 5 * ease(t)) * (1 - max(0, t - 0.6))
            field = np.maximum(field, 1 - np.hypot(XX - x, (YY - y) * 1.5) / max(r, 0.1))
        if t > 0.6:
            field -= (np.sin(XX * 1.7 + YY * 2.3) * 0.5 + 0.5) * (t - 0.6) * 2.4
        a[field > 0.0] = M; a[field > 0.35] = L; a[field > 0.7] = W
        if t < 0.85: a = outline(a, D)
        if rocks:
            for vx, vy, s in rk:
                if f == 0: continue
                x = C + vx * 14 * t; y = base - 2 - (vy * 20 * t - 24 * t * t)
                if y > base + 3: continue
                for dx in range(s + 1):
                    for dy in range(s + 1): put(a, x + dx, y + dy, M if dx == s or dy == s else L)
                put(a, x - 1, y, D); put(a, x, y - 1, D)
        out.append(a)
    return fin(out)

# VENENO / SANGUE: mancha que espirra + gotas (veneno ganha bolhas que estouram)
def splat(pal, seed=5, bubbly=True):
    W, L, M, D = pal
    rnd = random.Random(seed)
    lobes = [(rnd.uniform(0, 6.28), rnd.uniform(3, 7), rnd.uniform(1.5, 3)) for _ in range(9)]
    drops = [(rnd.uniform(0, 6.28), rnd.uniform(9, 15)) for _ in range(10)]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        g = ease(min(1, t / 0.35))
        field = 1 - np.hypot(XX - C, YY - C) / (2 + 4 * g)
        for ang, dist, r in lobes:
            x, y = C + math.cos(ang) * dist * g, C + math.sin(ang) * dist * g
            field = np.maximum(field, 1 - np.hypot(XX - x, YY - y) / (r * (0.5 + g)))
        shrink = max(0, t - 0.55) * 1.8
        field -= shrink
        a[field > 0] = M; a[field > 0.3] = L
        a[(field > 0.55) & (XX < C)] = W if t < 0.5 else L
        for ang, sp in drops:
            if 0 < f < 7:
                r = sp * ease(t) + 3
                x, y = C + math.cos(ang) * r, C + math.sin(ang) * r + t * 3
                disc(a, x, y, 1.2 * (1 - t * 0.5), L); put(a, x, y - 1, W)
        if bubbly and t > 0.4:
            for i, (ang, dist, r) in enumerate(lobes[:5]):
                bx, by = C + math.cos(ang) * dist * 0.6, C + math.sin(ang) * dist * 0.6 - (t - 0.4) * 10
                pop = 0.55 + i * 0.08
                if t < pop:
                    d = np.hypot(XX - bx, YY - by); a[(d < 1.8) & (d >= 0.9)] = L; put(a, bx - 0.5, by - 0.8, W)
                elif t < pop + 0.15:
                    for k in range(4): put(a, bx + math.cos(k * 1.57) * 2.5, by + math.sin(k * 1.57) * 2.5, W)
        out.append(outline(a, D))
    return fin(out)

# BURACO NEGRO / VAZIO: tudo espiralando pra dentro, nucleo preto com anel de luz, colapso e onda
def implosion(pal, accretion, seed=6):
    W, L, M, D = pal  # D = cor escura do vazio
    A1, A2 = accretion
    BLACK = rgba('050008')
    rnd = random.Random(seed)
    parts = [(rnd.uniform(0, 6.28), rnd.uniform(9, 15)) for _ in range(22)]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        if f < 7:
            core = 2 + 4 * ease(min(1, t / 0.5)) - max(0, t - 0.6) * 10
            core = max(core, 1)
            # disco de acrecao (elipse achatada girando)
            rx, ry = core * 2.3, core * 0.8
            d = np.hypot((XX - C) / rx, (YY - C) / ry)
            ang = np.arctan2(YY - C, XX - C)
            band = (d < 1) & (d > 0.62)
            bright = (np.sin(ang * 3 + t * 9) > 0)
            a[band] = A2; a[band & bright] = A1
            # anel de foton em volta do nucleo
            dc = np.hypot(XX - C, YY - C)
            a[(dc < core + 1.2) & (dc >= core)] = W
            a[dc < core] = BLACK
            # arco de lente em cima (luz dobrada)
            arc = (dc < core + 2.6) & (dc >= core + 1.6) & (YY < C - core * 0.3)
            a[arc] = A1
        # particulas sugadas em espiral
        for ang0, r0 in parts:
            r = r0 * (1 - ease(min(1, t * 1.25)))
            if r < 1.5 or f >= 7: continue
            ang = ang0 + (1 - r / r0) * 4
            col = W if r < 6 else (L if r < 10 else M)
            put(a, C + math.cos(ang) * r, C + math.sin(ang) * r * 0.75, col)
            put(a, C + math.cos(ang - 0.15) * (r + 1), C + math.sin(ang - 0.15) * (r + 1) * 0.75, M)
        if f == 7:  # colapso: ponto branco
            disc(a, C, C, 2, W); line(a, C - 7, C, C + 7, C, W); line(a, C, C - 4, C, C + 4, L)
        if f == 8:  # onda escura saindo
            dc = np.hypot(XX - C, YY - C)
            a[(dc < 12) & (dc >= 10.5)] = M; a[(dc < 10.5) & (dc >= 9.5)] = D
            put(a, C, C, W)
        if 0 < f < 7: a = outline(a, D)
        out.append(a)
    return fin(out)

# LUZ / SUPERNOVA / ESTELAR: clarao com raios longos + estrelinhas
def lightburst(pal, seed=7, star5=False):
    W, L, M, D = pal
    rnd = random.Random(seed)
    tw = [(rnd.uniform(0, 6.28), rnd.uniform(7, 15), rnd.randint(1, 7)) for _ in range(10)]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        rays = [0, 9, 14, 15, 12, 8, 5, 2, 0][f]
        rot = t * 0.6
        for k in range(8):
            ang = k * math.pi / 4 + rot
            ln = rays if k % 2 == 0 else rays * 0.55
            line(a, C, C, C + math.cos(ang) * ln, C + math.sin(ang) * ln, L if k % 2 else W)
            if k % 2 == 0 and ln > 4:
                line(a, C + math.cos(ang + 0.08) * 1, C + math.sin(ang + 0.08) * 1, C + math.cos(ang + 0.05) * ln * 0.6, C + math.sin(ang + 0.05) * ln * 0.6, L)
        core = [2, 5, 6, 5, 4, 3, 2, 1, 0][f]
        if core:
            disc(a, C, C, core + 1.5, M); disc(a, C, C, core + 0.6, L); disc(a, C, C, core, W)
        if star5 and 1 <= f <= 5:
            for k in range(5):
                ang = -math.pi / 2 + k * 2 * math.pi / 5
                line(a, C, C, C + math.cos(ang) * (core + 5), C + math.sin(ang) * (core + 5), W)
        for ang, dist, start in tw:  # estrelinhas de 4 pontas piscando
            if start <= f < start + 3:
                x, y = C + math.cos(ang) * dist, C + math.sin(ang) * dist
                s = 1 if f - start != 1 else 2
                line(a, x - s, y, x + s, y, W); line(a, x, y - s, x, y + s, W)
        out.append(outline(a, D) if f < 7 else a)
    return fin(out)

# RAIO / TEMPESTADE: raios em zigue-zague saindo do centro, piscando
def lightning(pal, seed=8):
    W, L, M, D = pal
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        rnd = random.Random(seed + f * 31)
        n = [3, 5, 6, 5, 4, 3, 2, 1, 0][f]
        for k in range(n):
            ang = rnd.uniform(0, 6.28); x, y = C, C
            ln = rnd.uniform(9, 15) * (1 - t * 0.4)
            steps = 5
            for s in range(steps):
                nx = C + math.cos(ang) * ln * (s + 1) / steps + rnd.uniform(-2, 2)
                ny = C + math.sin(ang) * ln * (s + 1) / steps + rnd.uniform(-2, 2)
                line(a, x, y, nx, ny, W if f < 4 else L)
                line(a, x + 1, y, nx + 1, ny, L)
                x, y = nx, ny
        if f < 5:
            disc(a, C, C, [2, 4, 4.5, 3, 2][f] + 1, M); disc(a, C, C, [2, 4, 4.5, 3, 2][f], W)
        if f >= 5:
            for k in range(6):
                ang = k + f
                put(a, C + math.cos(ang) * (f * 2), C + math.sin(ang) * (f * 2), L)
        out.append(outline(a, D) if f < 6 else a)
    return fin(out)

# PLANTA: folhas girando pra fora + po verde
def leaves(pal, seed=9):
    W, L, M, D = pal
    rnd = random.Random(seed)
    lv = [(i / 8 * 6.28 + rnd.uniform(-0.3, 0.3), rnd.uniform(9, 14), rnd.uniform(-3, 3)) for i in range(8)]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        if f < 3:
            disc(a, C, C, 2 + f * 2, M); disc(a, C, C, 1 + f * 1.4, L)
        for ang, dist, spin in lv:
            if f == 0: continue
            r = dist * ease(t) + 2
            x, y = C + math.cos(ang) * r, C + math.sin(ang) * r + t * t * 4
            rot = ang + spin * t
            ux, uy = math.cos(rot), math.sin(rot); vx, vy = -uy, ux
            s = 3 * (1 - t * 0.4)
            for i in np.linspace(-1, 1, 9):
                w = math.sqrt(max(0, 1 - i * i)) * s * 0.5
                for j in np.linspace(-1, 1, 5):
                    put(a, x + ux * i * s + vx * j * w, y + uy * i * s + vy * j * w, L if j < 0 else M)
            line(a, x - ux * s, y - uy * s, x + ux * s, y + uy * s, W if t < 0.5 else L)
        if t > 0.3:
            for k in range(8):
                ang = k * 0.8 + t
                put(a, C + math.cos(ang) * 7 * t * 1.5, C + math.sin(ang) * 7 * t * 1.5, W)
        out.append(outline(a, D) if t < 0.85 else a)
    return fin(out)

# VENTO / FANTASMA / AURORA / MULTIVERSO: arcos girando (redemoinho) que se abrem
def wind(pal, seed=10):
    W, L, M, D = pal
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        for k in range(3):
            r = 3 + k * 3.5 + ease(t) * 6
            start = t * 5 + k * 2.1
            span = 2.2 * (1 - t * 0.7)
            col = W if k == 0 else (L if k == 1 else M)
            for i in range(40):
                ang = start + span * i / 39
                rr = r + i / 39 * 1.5
                put(a, C + math.cos(ang) * rr, C + math.sin(ang) * rr * 0.8, col)
                if i > 30 and k < 2: put(a, C + math.cos(ang) * (rr + 1), C + math.sin(ang) * (rr + 1) * 0.8, L)
        if f < 3: disc(a, C, C, 2 - f * 0.5, W)
        for k in range(6):
            ang = k * 1.05 + t * 3
            put(a, C + math.cos(ang) * 13 * t, C + math.sin(ang) * 13 * t * 0.8, L)
        out.append(outline(a, D) if t < 0.7 else a)
    return fin(out)

# METAL: faiscas compridas quentes
def metal(pal, seed=11):
    W, L, M, D = pal
    rnd = random.Random(seed)
    st = [(rnd.uniform(0, 6.28), rnd.uniform(10, 16)) for _ in range(12)]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank()
        for ang, sp in st:
            if f == 0: continue
            r1 = sp * ease(t) + 1; r0 = max(0, r1 - 5 * (1 - t))
            y_off = t * t * 6
            line(a, C + math.cos(ang) * r0, C + math.sin(ang) * r0 + y_off * 0.5, C + math.cos(ang) * r1, C + math.sin(ang) * r1 + y_off, W if t < 0.3 else (L if t < 0.6 else M))
        if f < 3:
            disc(a, C, C, 3 - f, W)
            line(a, C - 5, C, C + 5, C, L); line(a, C, C - 5, C, C + 5, L)
        out.append(outline(a, D) if f < 4 else a)
    return fin(out)

# GLITCH: blocos RGB piscando
def glitch(pal, seed=12):
    cols = [rgba('3affc8'), rgba('ff3ad0'), rgba('ffffff'), rgba('2a2a3a')]
    out = []
    for f in range(N):
        t = f / (N - 1); a = blank(); rnd = random.Random(seed + f)
        n = int(10 * (1 - t)) + 2
        for _ in range(n):
            w, h = rnd.randint(2, 9), rnd.randint(1, 3)
            x, y = C + rnd.uniform(-10, 10) * (0.4 + t), C + rnd.uniform(-9, 9) * (0.4 + t)
            col = rnd.choice(cols[:3])
            for dx in range(w):
                for dy in range(h): put(a, x + dx, y + dy, col)
        if f % 3 == 1:
            for x in range(4, 28): put(a, x, C + rnd.randint(-3, 3), cols[2])
        out.append(a)
    return fin(out)

STYLES = {
    # atlas A (16 linhas)
    'fogo':       lambda: explosion(FIRE, SMOKE, 3),
    'agua':       lambda: splash(P('ffffff', '8fd8ff', '3a8ef0', '123a7a')),
    'bolha':      lambda: bubbles(P('ffffff', 'ffb3e6', 'ff6fc4', '7a1f5c')),
    'gelo':       lambda: shatter(P('ffffff', 'bff4ff', '5cc8f0', '1b4f7a')),
    'cristal':    lambda: shatter(P('ffffff', 'd6b8ff', '9a6cf0', '3b1f7a'), seed=13),
    'terra':      lambda: dust(P('d9b98a', 'a8794a', '6e4a2a', '33200f')),
    'areia':      lambda: dust(P('fff2c8', 'f0d08a', 'c49a52', '5c4320'), seed=14, rocks=False),
    'veneno':     lambda: splat(P('eaffa0', 'a6e83a', '5f9e1c', '233f0a')),
    'sangue':     lambda: splat(P('ff8a8a', 'e0283c', '8c0f22', '33040c'), seed=15, bubbly=False),
    'buraconegro':lambda: implosion(P('ffffff', 'ffd27a', 'b45cff', '1a0630'), (rgba('ffd27a'), rgba('ff7a1c'))),
    'vazio':      lambda: implosion(P('ffffff', 'd6a8ff', '8a3cf0', '140428'), (rgba('c98cff'), rgba('6a2ab8')), seed=16),
    'luz':        lambda: lightburst(P('ffffff', 'fff0a8', 'ffc23a', '7a4a0a')),
    'supernova':  lambda: lightburst(P('ffffff', 'fff8e0', 'ffd0a0', '7a3a1a'), seed=17),
    'estelar':    lambda: lightburst(P('ffffff', 'b8d0ff', '5a7aff', '14205c'), seed=18, star5=True),
    'raio':       lambda: lightning(P('ffffff', 'fff07a', 'ffc21a', '5c3a00')),
    'tempestade': lambda: lightning(P('ffffff', 'a8c8ff', '4a6ae0', '141f4a'), seed=19),
    # atlas B
    'planta':     lambda: leaves(P('eaffb0', '7ad84a', '3a9a3a', '123a14')),
    'vento':      lambda: wind(P('ffffff', 'c8f8e4', '7ad8b0', '1f5c48')),
    'fantasma':   lambda: wind(P('ffffff', 'e0e8ff', 'a0b0e8', '3a3a6a'), seed=20),
    'aurora':     lambda: wind(P('ffffff', '7affd8', 'b07aff', '1f3a5c'), seed=21),
    'metal':      lambda: metal(P('ffffff', 'ffe07a', 'ff8a2a', '4a2a1a')),
    'glitch':     lambda: glitch(None),
    'multiverso': lambda: wind(P('ffffff', 'ffb0ec', 'a06cff', '3a1a5c'), seed=22),
    'magnetico':  lambda: lightning(P('ffffff', 'ff9aa8', 'e84a5a', '4a0f1a'), seed=23),
}
ORDER_A = ['fogo','agua','bolha','gelo','cristal','terra','areia','veneno','sangue','buraconegro','vazio','luz','supernova','estelar','raio','tempestade']
ORDER_B = ['planta','vento','fantasma','aurora','metal','glitch','multiverso','magnetico']

if __name__ == '__main__':
    built = {k: STYLES[k]() for k in ORDER_A + ORDER_B}
    for name, order in (('atlasA', ORDER_A), ('atlasB', ORDER_B)):
        at = Image.new('RGBA', (64 * N, 64 * len(order)), (0, 0, 0, 0))
        for row, k in enumerate(order):
            at.paste(strip(built[k]), (0, row * 64))
        at.save(f'out/{name}.png')
    import pickle
    print('ok', Image.open('out/atlasA.png').size, Image.open('out/atlasB.png').size)
