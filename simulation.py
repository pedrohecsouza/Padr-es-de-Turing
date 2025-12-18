import numpy as np
import matplotlib.pyplot as plt 
from matplotlib import animation

# --- Parameters for three-species system (more organic/natural) ---
f = 0.029   # Feed rate (lower for slower, more organic growth)
k = 0.057   # Kill rate (slightly irregular)
Du = 0.16   # Diffusion of U (Reactant)
Dv = 0.08   # Diffusion of V (Product)
Dw = 0.04   # Diffusion of W (Inhibitor - faster for more influence)
dt = 1.0    # Time step
dx = 1.0    # Space step

# Inhibitor parameters
alpha = 0.15  # Inhibition strength
beta = 0.12   # Inhibitor production rate

class Grid:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        # Add small random noise to initial conditions
        self.U = np.ones((width, height)) + np.random.uniform(-0.01, 0.01, (width, height))
        self.V = np.zeros((width, height)) + np.random.uniform(0, 0.001, (width, height))
        self.W = np.zeros((width, height)) + np.random.uniform(0, 0.001, (width, height))
    
    def set_concentration(self, i, j, value, species='U'):
        if 0 <= i < self.width and 0 <= j < self.height:
            if species == 'U':
                self.U[i][j] = value
            elif species == 'V':
                self.V[i][j] = value
            else:
                self.W[i][j] = value

    def update(self, dt, Du, Dv, Dw, f, k, alpha, beta):
        # --- Diffusion (Laplacian) ---
        U_left  = np.roll(self.U,  1, axis=0)
        U_right = np.roll(self.U, -1, axis=0)
        U_up    = np.roll(self.U,  1, axis=1)
        U_down  = np.roll(self.U, -1, axis=1)
        
        V_left  = np.roll(self.V,  1, axis=0)
        V_right = np.roll(self.V, -1, axis=0)
        V_up    = np.roll(self.V,  1, axis=1)
        V_down  = np.roll(self.V, -1, axis=1)
        
        W_left  = np.roll(self.W,  1, axis=0)
        W_right = np.roll(self.W, -1, axis=0)
        W_up    = np.roll(self.W,  1, axis=1)
        W_down  = np.roll(self.W, -1, axis=1)
        
        laplacian_U = (U_left + U_right + U_up + U_down - 4 * self.U) / (dx**2)
        laplacian_V = (V_left + V_right + V_up + V_down - 4 * self.V) / (dx**2)
        laplacian_W = (W_left + W_right + W_up + W_down - 4 * self.W) / (dx**2)
        
        # --- Reaction with inhibitor ---
        inhibition_factor = 1.0 / (1.0 + alpha * self.W)
        reaction = self.U * (self.V ** 2) * inhibition_factor
        
        # Update U (Reactant): Diffusion - Reaction + Feed
        self.U += (Du * laplacian_U - reaction + f * (1 - self.U)) * dt
        
        # Update V (Product): Diffusion + Reaction - Kill
        self.V += (Dv * laplacian_V + reaction - (f + k) * self.V) * dt
        
        # Update W (Inhibitor): Diffusion + Production from V - Decay
        self.W += (Dw * laplacian_W + beta * self.V - k * self.W) * dt

# --- Simulation Setup ---
grid_size = 200
grid = Grid(grid_size, grid_size)

# More organic initialization - fewer, irregular seeds
center = grid_size // 2
num_seeds = 8  # Fewer seeds for less symmetry
for seed in range(num_seeds):
    # More random placement
    i = int(np.random.normal(center, grid_size // 3))
    j = int(np.random.normal(center, grid_size // 3))
    blob_r = np.random.randint(4, 12)  # Varying sizes
    
    for di in range(-blob_r, blob_r):
        for dj in range(-blob_r, blob_r):
            if i+di >= 0 and i+di < grid_size and j+dj >= 0 and j+dj < grid_size:
                dist = np.sqrt(di**2 + dj**2)
                if dist < blob_r * np.random.uniform(0.6, 1.2):  # Irregular edges
                    intensity = (1 - dist/blob_r) * np.random.uniform(0.3, 0.6)
                    grid.set_concentration(i + di, j + dj, max(0.3, 1 - intensity), species='U')
                    grid.set_concentration(i + di, j + dj, intensity, species='V')
                    grid.set_concentration(i + di, j + dj, intensity * 0.3, species='W')

# --- Main Loop ---
num_steps = 30000  # More steps for better pattern development
steps_per_frame = 300

Vs = []

for step in range(num_steps // steps_per_frame):
    for _ in range(steps_per_frame):
        grid.update(dt, Du, Dv, Dw, f, k, alpha, beta)
    
    Vs.append(grid.V.copy())


# --- Visualization (Product only) ---
fig, ax = plt.subplots(figsize=(8, 8))

im = ax.imshow(Vs[0], cmap='Reds', vmin=0, vmax=0.5)
ax.set_title('Product (V)')
ax.axis('off')

def update_frame(frame):
    im.set_array(Vs[frame])
    return [im]

ani = animation.FuncAnimation(fig, update_frame, frames=len(Vs), interval=30, blit=False)

plt.tight_layout()
plt.show()
