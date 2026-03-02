import time 
import random
import math
import matplotlib.pyplot as plt


nodes = {}
edges = []

filename = f"random_city_{int(time.time())}.png"


CITY_SIZE = 120
CENTER = CITY_SIZE / 2

MIN_BLOCK = 8
MAX_BLOCK_EDGE = 30
MAX_BLOCK_CENTER = 16

blocks = [(0, 0, CITY_SIZE, CITY_SIZE)]
v_roads = set()
h_roads = set()

def density(x, y):
    d = math.hypot(x - CENTER, y - CENTER)
    return max(0.2, 1 - d / CENTER)

def split_block(block):
    x, y, w, h = block
    d = density(x + w / 2, y + h / 2)
    max_block = int(MAX_BLOCK_EDGE - d * (MAX_BLOCK_EDGE - MAX_BLOCK_CENTER))

    if w > max_block and random.random() < 0.5:
        s = random.randint(MIN_BLOCK, w - MIN_BLOCK)
        v_roads.add(x + s)
        return [(x, y, s, h), (x + s, y, w - s, h)]

    if h > max_block:
        s = random.randint(MIN_BLOCK, h - MIN_BLOCK)
        h_roads.add(y + s)
        return [(x, y, w, s), (x, y + s, w, h)]

    return [block]

changed = True
while changed:
    changed = False
    new_blocks = []
    for b in blocks:
        parts = split_block(b)
        if len(parts) > 1:
            changed = True
        new_blocks.extend(parts)
    blocks = new_blocks

plt.figure(figsize=(9, 9))

# обычные дороги
for (x1, y1), (x2, y2) in edges:
    plt.plot([x1, x2], [y1, y2], color="gray", linewidth=1)

# магистрали
plt.plot([CENTER, CENTER], [0, CITY_SIZE], color="black", linewidth=2)
plt.plot([0, CITY_SIZE], [CENTER, CENTER], color="black", linewidth=2)
plt.plot([0, CITY_SIZE], [0, CITY_SIZE], color="black", linewidth=2)

plt.title("Навигационная карта города (плотнее к центру)")
plt.axis("equal")
plt.axis("off")
plt.show()



# все координаты дорог
xs = sorted(v_roads | {0, CITY_SIZE})
ys = sorted(h_roads | {0, CITY_SIZE})

nodes = {(x, y) for x in xs for y in ys}
edges = []

# вертикальные рёбра
for x in xs:
    for y1, y2 in zip(ys, ys[1:]):
        edges.append(((x, y1), (x, y2)))

# горизонтальные рёбра
for y in ys:
    for x1, x2 in zip(xs, xs[1:]):
        edges.append(((x1, y), (x2, y)))



plt.figure(figsize=(9, 9))

# обычные дороги
for (x1, y1), (x2, y2) in edges:
    plt.plot([x1, x2], [y1, y2], color="gray", linewidth=1)

# магистрали
plt.plot([CENTER, CENTER], [0, CITY_SIZE], color="black", linewidth=2)
plt.plot([0, CITY_SIZE], [CENTER, CENTER], color="black", linewidth=2)
plt.plot([0, CITY_SIZE], [0, CITY_SIZE], color="black", linewidth=2)

plt.title("Навигационная карта города (плотнее к центру)")
plt.axis("equal")
plt.axis("off")
plt.show()



plt.savefig(filename, dpi=300, bbox_inches="tight")
