# Escape Velocity Simulation

## Overview

This project simulates the launch of a hypothetical rocket from Earth to study the conditions required to escape its gravitational field. Three mathematical models of increasing complexity are developed using ordinary differential equations (ODEs) based on Newton's laws.

The theoretical escape velocity at altitude $h$ is:

$$
v_e=\sqrt{\frac{2GM}{R+h}}
$$

where $G$ is the gravitational constant, $M$ is Earth's mass, and $R$ is Earth's radius. At the surface, the theoretical escape velocity is approximately **11.186 km/s**.

## Mathematical Models

### 1. Ideal Model — Gravity

The rocket is given an initial upward velocity. Gravity is the only force acting on it.

$$
\frac{dh}{dt}=v,\qquad
\frac{dv}{dt}=-\frac{GM}{(R+h)^2}
$$

Six initial velocities are tested: 8, 9.5, 10.5, 11, 11.2, and 12 km/s.

### 2. Propulsion and Fuel Consumption

The rocket starts from rest and accelerates due to engine thrust. Its mass decreases as fuel is consumed.

$$
\frac{dh}{dt}=v,\qquad
\frac{dv}{dt}=\frac{T}{m}-\frac{GM}{(R+h)^2},\qquad
\frac{dm}{dt}=-\dot m_f
$$

When fuel runs out, thrust and fuel consumption become zero, and the rocket continues under gravity alone.

### 3. Atmospheric Drag

The previous model is extended by including air resistance and an exponential approximation of atmospheric density:

$$
\rho(h)=\rho_0e^{-h/H},\qquad D=\frac{1}{2}\rho(h)C_d A v|v|
$$

The acceleration equation becomes:

$$
\frac{dv}{dt}=\frac{T-D}{m}-\frac{GM}{(R+h)^2}
$$

The drag term opposes motion during both ascent and descent. The second and third models use the same hypothetical rocket parameters and initial fuel masses to isolate the effect of atmospheric resistance.

| Parameter | Value |
|---|---:|
| Dry mass | 10,000 kg |
| Engine thrust | 15,000,000 N |
| Specific impulse | 450 s |
| Drag coefficient | 0.3 |
| Cross-sectional area | 10 m² |
| Sea-level air density | 1.225 kg/m³ |
| Atmospheric scale height | 8,500 m |

## Numerical Method

The systems of ODEs are solved using the adaptive **Runge–Kutta 4(5) method (RK45)** through SciPy's `solve_ivp`. The method compares fourth- and fifth-order approximations to estimate local numerical error and adjust the integration step.

Each model uses a `for` loop to vary an initial condition and compare altitude over time. Integration stops if the rocket returns to Earth's surface, or when the maximum simulation time of 300,000 seconds is reached.

Escape is assessed for outward motion after thrust has ended and atmospheric drag is negligible, using the local escape velocity or the equivalent non-negative specific mechanical energy criterion.

## Results and Discussion

### Model 1: Ideal Motion

| Initial velocity (km/s) | Result |
|---:|---|
| 8.0 | Does not escape |
| 9.5 | Does not escape |
| 10.5 | Does not escape |
| 11.0 | Does not escape |
| 11.2 | Escapes |
| 12.0 | Escapes |

The numerical results agree with the theoretical escape velocity. Velocities below 11.186 km/s produce gravitationally bound trajectories, while the two higher velocities allow escape.

![Model 1 results: altitude over time for different initial velocities](images/20mod1.png)

*Figure 1. Ideal model: comparison of trajectories under gravity alone.*

### Models 2 and 3: Propulsion and Atmospheric Drag

| Initial fuel mass (kg) | Propulsion | Atmospheric drag |
|---:|---|---|
| 30,000 | Does not escape | Does not escape |
| 80,000 | Does not escape | Does not escape |
| 110,000 | Does not escape | Does not escape |
| 125,000 | Escapes | Does not escape |
| 140,000 | Escapes | Escapes |
| 160,000 | Escapes | Escapes |

#### Model 2: Propulsion and Fuel Consumption

![Model 2 results: altitude over time for different initial fuel masses](images/20mod2.png)

*Figure 2. Rocket trajectories with thrust and fuel consumption, without atmospheric drag.*

#### Model 3: Atmospheric Drag

![Model 3 results: altitude over time with atmospheric drag](images/20mod3.png)

*Figure 3. Rocket trajectories with thrust, fuel consumption, and atmospheric drag.*

#### Comparison

The most relevant result is obtained with **125,000 kg of fuel**: the rocket escapes without atmospheric drag but fails to escape when air resistance is included. Drag reduces the mechanical energy available for escape.

Among the tested conditions, the smallest successful fuel mass increases from 125,000 kg to 140,000 kg when atmospheric drag is introduced. These are the smallest successful values tested, not exact minimum fuel requirements.

The altitude plots use solid green lines for escape trajectories and dashed red lines for non-escape trajectories. Symmetric logarithmic axes can help distinguish trajectories with very different altitudes and durations.

These results apply to the simplified hypothetical rocket and atmosphere, not to a real launch vehicle. Earth's rotation and the gravitational influence of other celestial bodies are neglected.

## Installation and Execution

1. Install [Python 3](https://www.python.org/downloads/) if it is not already installed.
2. On the project's GitHub repository, select **Code → Download ZIP** and extract the downloaded folder. Alternatively, clone the repository using the URL provided by GitHub.
3. Open the extracted project folder in Visual Studio Code and open a terminal.
4. Install the required libraries:

   ```bash
   python -m pip install numpy scipy matplotlib
   ```

5. Run each model individually from the project directory:

   ```bash
   python 01_caso_ideal.py
   python 02_propulsion.py
   python 03_resistencia_aire.py
   ```

   If your system uses `python3` instead of `python`, replace the command accordingly.

The programs display the simulation plots. If using Jupyter Notebook, run the imports and model definitions first, then execute the entire plotting block (from `plt.figure()` to `plt.show()`) in the same cell.

## Use of Artificial Intelligence

OpenAI's ChatGPT was used as a support tool during the development of this project, particularly for:

- Understanding the physical principles and differential equations.
- Developing and debugging the Python code
- Understanding the implementation of the RK45 numerical method.
- Improving data visualization.

AI-generated suggestions were reviewed and adapted throughout the development process. The author is responsible for the final implementation, the interpretation of the results, and the conclusions of the project.

---

*Undergraduate Modeling and Simulation project.*



