from matplotlib.patches import FancyArrowPatch
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import odeint


L, d = 5.0, 3.0   
g = 9.81          
m = 0.1           
a = L
b = np.sqrt(L**2 - d**2)

def system_dynamics(state, t):
    phi, dphi = state
    term1 = (a**2 * np.sin(phi)**2 + b**2 * np.cos(phi)**2)
    term2 = (a**2 - b**2) * np.sin(phi) * np.cos(phi)
    

    d2phi = (-g * b * np.cos(phi) - dphi**2 * term2) / term1
    return [dphi, d2phi]


phi0 = np.pi / 2
v0 = 2.0  
dphi0 = v0 / a
state0 = [phi0, dphi0]


t = np.linspace(0, 10, 100)
solution = odeint(system_dynamics, state0, t)
phis = solution[:, 0]

fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-a-1, a+1); ax.set_ylim(-b-2, b+1)
ax.set_aspect('equal')

ARROW_L = 1.5 
t1_arrow = FancyArrowPatch((0, 0), (0, 0), color='green', arrowstyle='-|>', mutation_scale=15, lw=3, label='Натяжение T1')
t2_arrow = FancyArrowPatch((0, 0), (0, 0), color='green', arrowstyle='-|>', mutation_scale=15, lw=3, label='Натяжение T2')
ax.add_patch(t1_arrow)
ax.add_patch(t2_arrow)
t_el = np.linspace(0, 2*np.pi, 200)
ax.plot([-d, d], [0, 0], 'ro', label='Гвоздики (Фокусы)', alpha = 1)
line1, = ax.plot([], [], 'black', lw=1, alpha=1) 
line2, = ax.plot([], [], 'black', lw=1, alpha=1) 
bead, = ax.plot([], [], 'bo', markersize=10)    
gravity_arrow = ax.annotate('', xy=(0, 0), xytext=(0, 0),
                            arrowprops=dict(arrowstyle="->", color='red', lw=2))


def update(frame):
    phi = phis[frame]
    x, y = a * np.cos(phi), b * np.sin(phi)

    dx1, dy1 = -d - x, 0 - y               
    len1 = np.sqrt(dx1**2 + dy1**2)        
 
    t1_end = (x + (dx1/len1) * ARROW_L, y + (dy1/len1) * ARROW_L)
    t1_arrow.set_positions((x, y), t1_end)

    # --- Расчет стрелки T2 (к правому гвоздику) ---
    dx2, dy2 = d - x, 0 - y
    len2 = np.sqrt(dx2**2 + dy2**2)
    t2_end = (x + (dx2/len2) * ARROW_L, y + (dy2/len2) * ARROW_L)
    t2_arrow.set_positions((x, y), t2_end)

    line1.set_data([-d, x], [0, y])
    line2.set_data([d, x], [0, y])
    bead.set_data([x], [y])
    
    gravity_arrow.set_position((x, y))
    gravity_arrow.xy = (x, y - 1)
    gravity_arrow.rotate = np.pi
    
    return line1, line2, bead, gravity_arrow, t1_arrow, t2_arrow

ani = FuncAnimation(fig, update, frames=len(t), blit=True, interval=20)

print("Сохранение физической модели...")
ani.save('physics.gif', writer='pillow', fps=30)
plt.show()
