# projets-python-espace

Simulations simples en 2D réalisées en Python (`math` et `matplotlib`) sur la trajectoire d'une sonde par rapport à une planète et l'orbite d'une planète par rapport à un trou noir

---

## 1.Trajectoire sonde par rapport à une planète 
**Fichier :** `Projet-trajectoire-sonde.py`

* **Principe :** Une sonde croise la trajectoire d'une planète en mouvement. À chaque intervalle de temps (`dt`), le programme calcule la distance entre les deux astres avec Pythagore et l'attraction gravitationnelle subie par la sonde.
* **Observation :** Grâce à l'affichage des positions à intervalles réguliers, on observe que les points de la sonde s'écartent de plus en plus au fur et a mesure que la sonde se rapproche de la planète.
* **Limites :** La physique utilisée est simplifiée car la simulation ne prends pas en compte l'impact de tout autres corps.

<img width="796" height="677" alt="1" src="https://github.com/user-attachments/assets/7fc33100-a132-4507-b24e-439eec2edcb4" />


---

## 2. Orbite d'une planète autour d'un trou noir
**Fichier :** `Projet-orbite-planète-trounoir.py`

* **Principe :** Une planète est lancée près d'un trou noir massif fixe au centre `(0, 0)`. En changeant sa vitesse de départ, on peut tester plusieurs cas.
* **Observation :** Plus la vitesse initiale de la planète est élevée plus l'impact du trou noir semble faible sur son orbite, quand la vitesse est trop faible, la planète fonce vers le centre du troue noir et par conséquent la simulation s'arrête.
* **Limites :** La simulation est simplifiée, en 2D, n'utilise pas la théorie de la relativité générale et fonctionne par petits pas de temps fixes (dt).

Vitesse faible : <img width="796" height="672" alt="image" src="https://github.com/user-attachments/assets/b26d5105-4c27-4204-8a44-954f305248f9" />


Vitesse forte : <img width="797" height="672" alt="2 2" src="https://github.com/user-attachments/assets/e4d05f1a-2784-4926-b9e1-8f33101d83e1" />


---


## Comment lancer les scripts ?

Il faut avoir python d'installé et ces scripts requièrent la bibliothèque `matplotlib`.



