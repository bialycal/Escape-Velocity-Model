import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

#-----CASO 1------
#AQUÍ NO SE CONSIDERA MOTOR, ATMÓSFERA NI COMBUSTIBLE
#SÓLO LA GRAVEDAD Y UNA SOLA VELOCIDAD INICIAL
#La velocidad de escape es raíz de ((2 * G * M) / (R * h))
G = 6.67430e-11
M = 5.972e24
R = 6.371e6
tiempo = 300_000 #segundos

H0 = 0.0
velocidades_iniciales = [8000, 9500, 10500, 11000, 11200, 12000] #están en m/s

#-------SISTEMA DE ECUACIONES DIFERENCIALES----------
def modelo(t, estado): 
    h, v = estado
    dh_dt = v
    dv_dt = -(G * M) / (R + h)**2
    return [dh_dt, dv_dt]

#DETECTAR SI EL COHETE REGRESA A LA SUPERFICIE
def altitud(t, estado):
    return estado[0]

altitud.terminal = True
altitud.direction = -1

v_escape = np.sqrt(2 * G * M / (R + H0))

plt.figure(figsize=(10, 6))

#Variar las condiciones iniciales
for v0 in velocidades_iniciales:
    sol = solve_ivp(
        modelo,
        (0, tiempo),
        [H0, v0],
        method="RK45",
        events=altitud,
        rtol=1e-8,
        atol=[1e-3, 1e-6],
        max_step=120
    )

    t = sol.t
    h = np.maximum(sol.y[0], 0)

    # Determinar si el cohete escapa
    if v0 >= v_escape:
        color = "green"
        estilo = "-"
    else:
        color = "red"
        estilo = "--"

    #Esto es para graficar tiempo en horas y altitud en kilómetros
    plt.plot(t / 3600, h / 1000,
             color=color, linestyle=estilo)

#Configuración de la gráfica
plt.xlabel("Tiempo (horas)")
plt.ylabel("Altitud (km)")
plt.title("Caso ideal: gravedad terrestre")

plt.xscale("symlog", linthresh=0.03)
plt.yscale("symlog", linthresh=100)

plt.xlim(left=0)
plt.ylim(bottom=0)
plt.grid(True, alpha=0.25)
plt.tight_layout()
plt.show()

#La luna está a 384000 km de la Tierra (363300 en el perigeo y a 405500 en el apogeo)
#A los 100 km un avión "entraría en órbita" (la atmósfera es tan delgada que el avión necesitaría volar a 28000 km/h para mantenerse a flote)
#Los satélites Low Earth orbit están entre los 160km y los 2000km
#Los Medium Earth Orbit están entre los 2000 y los 35786
#Los Geostationary Earth Orbit están a 35786 kkm de altura
