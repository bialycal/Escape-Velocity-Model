import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp


G = 6.67430e-11
M = 5.972e24
R = 6.371e6
tiempo = 300_000

#Parámetros del cohete
masa_seca = 10_000 #kg
empuje = 15_000_000 #N
ISP = 450 #segundos
g0 = 9.80665 #m/s^2
consumo = empuje / (ISP * g0) #kg/s

H0 = 0.0
V0 = 0.0

combustibles_iniciales = [30_000, 80_000, 110_000, 125_000, 140_000, 160_000]


#Sistema de ecuaciones diferenciales
def modelo(t, estado):
    h, v, m = estado
    if m > masa_seca:
        T = empuje
        dm_dt = -consumo
    else:
        T = 0
        dm_dt = 0
    dh_dt = v
    dv_dt = T / m - (G * M) / (R + h)**2

    return [dh_dt, dv_dt, dm_dt]


#Detectar el impacto contra la Tierra
def altitud(t, estado):
    return estado[0]

altitud.terminal = True
altitud.direction = -1

plt.figure(figsize=(10, 6))

#Variar la cantidad inicial de combustible
for combustible in combustibles_iniciales:
    masa_inicial = masa_seca + combustible

    sol = solve_ivp(
        modelo,
        (0, tiempo),
        [H0, V0, masa_inicial],
        method="RK45",
        events=altitud,
        rtol=1e-8,
        atol=[1e-3, 1e-6, 1e-5],
        max_step=120
    )

    if not sol.success:
        raise RuntimeError(sol.message)
    t = sol.t

    h = np.maximum(sol.y[0], 0)

    v = sol.y[1]

    m = sol.y[2]


    #Velocidad de escape a la altitud final
    v_escape = np.sqrt(2 * G * M / (R + h[-1]))


    #Determinar si el cohete escapa
    if (m[-1] <= masa_seca and

        v[-1] >= v_escape and

        sol.t_events[0].size == 0):


        color = "green"
        estilo = "-"
    else:

        color = "red"

        estilo = "--"

    plt.plot(t / 3600, h / 1000,
             color=color, linestyle=estilo, linewidth=2)


plt.xlabel("Tiempo (horas)")

plt.ylabel("Altitud (km)")
plt.title("Caso 2: Propulsión y masa variable")

plt.xscale("symlog", linthresh=1)
plt.yscale("symlog", linthresh=1000)


plt.xticks([0, 0.5, 1, 2, 5, 10, 20, 50, 83],

           ["0", "0.5", "1", "2", "5", "10", "20", "50", "83"])


plt.yticks([0, 1000, 10000, 100000, 1000000],
           ["0", "1,000", "10,000", "100,000", "1,000,000"])

plt.xlim(0, tiempo / 3600)
plt.ylim(bottom=0)

plt.grid(True, alpha=0.25)
plt.tight_layout()
plt.show()
