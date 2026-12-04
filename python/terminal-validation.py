import numpy as np
from matplotlib import pyplot as plt
from scipy.integrate import solve_ivp

k = 0.21  # kg/m, (0.5*rho*Cd*A)  drag constant for a belly position skydiver 
m = 70    # kg, mass of the object
g = 9.81
def dvdt(t, v):   # dv/dt = g - (k*v^2)/m 
    return g-(k*v**2)/m
v0 = 0  #inital velocity

t = np.linspace(0, 30, 300)
sol_m2 = solve_ivp(dvdt, t_span=(0,max(t)), y0=[v0], t_eval=t)
plt.plot(t,sol_m2.y[0], color='navy')
plt.xlabel('t')
plt.ylabel('v(t)')
plt.savefig('skydiver.png', dpi=150, bbox_inches='tight')
plt.show()

