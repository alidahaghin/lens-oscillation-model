import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# parameters for lens
m = 2e-4      # mass
k = 1.5       # stiffness
c = 0.04      # damping
R = 0.0068    # distance from rotation center

# saccade input parameters
theta_0 = np.deg2rad(10)
a = 300
t0 = 0.02


t_span = (0, 0.2)                  # time range
t_eval = np.linspace(0, 0.2, 2000)

# angular acceleration (from sigmoid)


def theta_ddot(t):
    exp_term = np.exp(-a * (t - t0))
    return theta_0 * a**2 * exp_term * (exp_term - 1) / (1 + exp_term)**3

# ODE for lens motion (simple mass-spring-damper)


def system(t, y):
    x = y[0]
    v = y[1]

    dxdt = v
    dvdt = -(c/m)*v - (k/m)*x - R * theta_ddot(t)

    return [dxdt, dvdt]


sol = solve_ivp(system, t_span, [0, 0], t_eval=t_eval)

t = sol.t * 1000    # ms
x = sol.y[0] * 1000  # mm

# plotting
plt.figure(figsize=(6, 4))
ax = plt.gca()
ax.grid(True, linestyle=':', linewidth=0.8, color='gray', alpha=0.3)
plt.plot(t, x, color='red', linewidth=2.5)
plt.axhline(0, linestyle='--', linewidth=1, color='black')


plt.xlabel("Time (ms)")              # labels
plt.ylabel("Lens displacement (mm)")

plt.tight_layout()
plt.show()
