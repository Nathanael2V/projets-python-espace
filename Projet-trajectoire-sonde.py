import math
import matplotlib.pyplot as plt

#constantes physiques
g = 1
M_planete = 800
dt = 0.02

#données planète
x_planete = 8.0
y_planete = 0.0
v_planete = -1.5

#données sonde
x_sonde = -2.0
y_sonde = -7.0
vx_sonde = 0.5
vy_sonde = 3.2

#stockage position
X_p = []
Y_p = []
X_s = []
Y_s = []

for i in range(500):
  #sauvegarde des postions
  X_p.append(x_planete)
  Y_p.append(y_planete)
  X_s.append(x_sonde)
  Y_s.append(y_sonde)

  #calcul distance planète-sonde
  dx = x_planete - x_sonde
  dy = y_planete - y_sonde
  d = math.sqrt(dy**2 + dx**2)
  if d < 0.6:
    break

  #calcul attraction
  a = (g * M_planete) / (d**2)
  ax = a * (dx / d)
  ay = a * (dy / d)

  #actualisation vitesse   
  vx_sonde = vx_sonde + ax * dt
  vy_sonde = vy_sonde + ay * dt

  #actualisation distance
  x_sonde = x_sonde + vx_sonde * dt
  y_sonde = y_sonde + vy_sonde * dt
  x_planete = x_planete + v_planete * dt

#affichage des trajectoires
plt.plot(X_p, Y_p)
plt.scatter(X_p[::10], Y_p[::10])

plt.plot(X_s, Y_s)
plt.scatter(X_s[::10], Y_s[::10])

plt.title("Simulation Trajectoire Sonde")
plt.grid()
plt.show()


  
