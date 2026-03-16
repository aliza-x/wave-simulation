import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Wave parameters
amplitude2 = 0.5
frequency2 = 2.0
speed2 = 1.5
amplitude = 1.0
frequency = 1.0
speed = 1.0
L = 10
x = np.linspace(0, L, 500)
k = 2 * np.pi / L #wave number  
omega = 2 * np.pi * frequency

# Plot setup
fig, ax = plt.subplots()
line, = ax.plot(x, np.zeros_like(x), lw=2)
ax.set_ylim(-1.5*amplitude, 1.5*amplitude)
ax.set_xlabel('Position (x)')
ax.set_ylabel('Displacement (y)')
ax.set_title('1D Wave Simulation')

# Animation function
def update(frame):
    t = frame / 30

    y1 = amplitude * np.sin(k*x - omega*t*speed)
    y2 = amplitude2 * np.sin(k*x - 2*np.pi*frequency2*t*speed2)  # second wave
    y = y1 + y2  # add them together
    line.set_ydata(y)
    return line,

anim = FuncAnimation(fig, update, frames=300, interval=30, blit=True)

def on_key(event):
    global amplitude, frequency
    if event.key == 'w':
        amplitude += 0.1
    elif event.key == 's':
        amplitude -= 0.1
    elif event.key == 'd':
        frequency += 0.1
    elif event.key == 'a':
        frequency -= 0.1

fig.canvas.mpl_connect('key_press_event', on_key)

anim = FuncAnimation(fig, update, frames=300, interval=30, blit=True)
def on_key(event):
    global anim
    if event.key == 'q':  # press 'q' to stop
        plt.close()  # closes the window
plt.show()

