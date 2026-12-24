import math
import matplotlib.pyplot as plt

#constantes physiques
g = 1
M_trouenoir = 250
dt = 0.02

#données tou noir
x_trounoir = 0
y_trounoir = 0

#données planète
x_planète = 10
y_planète = -10
vx = 1
vy = 1

#stockage postion planète
X = []
Y = []

for i in range(2000):
    X.append(x_planète)
    Y.append(y_planète)

    dx = x_planète 
    dy = y_planète 
    d = math.sqrt(dx**2 + dy**2)
    if d <= 1:
        break

    #calcul attraction
    a = (g * M_trouenoir) / (d**2)
    ax = -a * (x_planète / d)
    ay = -a * (y_planète / d)

    #actualisation vitesse
    vx = vx + ax * dt
    vy = vy + ay * dt

    #actualisation postion
    x_planète = x_planète + vx * dt
    y_planète = y_planète + vy * dt

#affichage
plt.scatter([0], [0], color="black", s=250)  
plt.plot(X, Y, color="green")
plt.scatter(X ,Y, color="green", s=25)


plt.title("Orbite d'une planète autour d'un trou noir")
plt.grid()
plt.show()


