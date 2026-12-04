# Simulation Learning Path

My journey learning simulation for flight dynamics and robotics with Simulink and Python. The goal is to build up to a 6DOF rocket flight simulator.

## Repository structure
- `simulink/`: Simulink models
- `python/`: Python scripts and result plots

## 1. Mass-spring-damper
`simulink/MassDampedSpring.slx`: solves m·x'' = F − c·x' − k·x with m = 2 kg, c = 2 N·s/m, k = 20 N/m. The step response oscillates and settles at F/k.

## 2. PD-controlled cars
`simulink/PD_Control2Cars.slx`: car 1 drives at a constant 10 m/s from x = 50 m. Car 2 starts at rest and uses a PD controller on the position error to catch up and match its speed.

## 3. Projectile motion
- Simulink: `simulink/ProjectileMotionSim.slx`
- Python: `python/projectile-motion.py` (NumPy + Matplotlib)

A projectile launched from 50 m with 5 m/s horizontal and 10 m/s vertical speed. Flight time about 4.4 s, peak height about 55 m.

![Projectile trajectory](python/projectile.png)

## 4. Skydiver terminal velocity
- Simulink: `simulink/TerminalVelocity.slx`
- Python: `python/terminal-validation.py` (`solve_ivp`, compared with the exact solution)

A skydiver with quadratic air drag: m·v' = mg − k·v², with m = 70 kg and k = 0.21 kg/m. Velocity approaches the terminal velocity √(mg/k) ≈ 57 m/s. The Simulink and Python results agree.

![Skydiver velocity](python/skydiver.png)

## Next steps
- 3DOF and 6DOF rocket model
- Atmosphere model (density changing with altitude)
- Validation against OpenRocket and RocketPy