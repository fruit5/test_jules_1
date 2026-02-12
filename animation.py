import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

def create_animation(filename="sine_wave.gif"):
    fig, ax = plt.subplots()
    xdata, ydata = [], []
    ln, = plt.plot([], [], 'r-', animated=True)

    def init():
        ax.set_xlim(0, 2*np.pi)
        ax.set_ylim(-1.5, 1.5)
        return ln,

    def update(frame):
        xdata.append(frame)
        ydata.append(np.sin(frame))
        ln.set_data(xdata, ydata)
        return ln,

    frames = np.linspace(0, 2*np.pi, 128)
    ani = FuncAnimation(fig, update, frames=frames,
                        init_func=init, blit=True)

    # Save the animation as a GIF
    writer = PillowWriter(fps=30)
    ani.save(filename, writer=writer)
    print(f"Animation saved to {filename}")

if __name__ == "__main__":
    create_animation()
