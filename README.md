# Escape Velocity Simulation

![Newton's cannonball illustration](images/ilustracion.webp)

This project simulates the launch of a hypothetical rocket from Earth to study the conditions required to escape its gravitational field. The model is based on Newton's laws and is developed in four stages.

## Mathematical Model

The theoretical escape velocity is:

$$
v_e = \sqrt{\frac{2GM}{R+h}}
$$

The rocket's vertical motion is described by:

$$
\frac{dh}{dt}=v, \qquad
\frac{dv}{dt}=\frac{T-D}{m}-\frac{GM}{(R+h)^2}, \qquad
\frac{dm}{dt}=-\dot m_f
$$

Here, $h$ is altitude, $v$ is velocity, $m$ is rocket mass, $T$ is thrust, $D$ is signed atmospheric drag, and $\dot m_f$ is fuel consumption rate. $G$, $M$, and $R$ denote the gravitational constant, Earth's mass, and Earth's radius.

## Simulation Stages

1. **Ideal:** gravity only, with an initial launch velocity.
2. **Propulsion:** thrust and decreasing mass due to fuel consumption.
3. **Atmospheric drag:** air resistance and altitude-dependent density.
4. **Atmospheric winds:** two-dimensional motion with wind effects.

## Numerical Method: RK45

The differential equations are solved using **Runge–Kutta 4(5)** (`scipy.integrate.solve_ivp`). RK45 evaluates the equations at intermediate points, compares fourth- and fifth-order estimates to control numerical error, and automatically adjusts the time step.

The simulation compares altitude, velocity, fuel consumption, and whether the rocket reaches an escape trajectory.

## Tools

Python, NumPy, SciPy, and Matplotlib.

*Undergraduate Modeling and Simulation project.*

