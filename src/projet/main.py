<<<<<<< HEAD





=======
from math import isqrt
>>>>>>> refs/remotes/origin/master
import random
import time
from math import isqrt


'''




>>>>>>> master
def Premier_V1(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

#le même, mais on rajoute 2 opérations supplémentaire O (n)

def Premier_V2(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, n, 2):
        if n % i == 0:
            return False
    return True



n = 200000033

debut = time.perf_counter()
res1 = Premier_V1(n)
t1 = time.perf_counter() - debut

debut = time.perf_counter()
res2 = Premier_V2(n)
t2 = time.perf_counter() - debut

print(f"Premier_V1({n}) = {res1} en {t1:.4f} s")
print(f"Premier_V2({n}) = {res2} en {t2:.4f} s")
print(f"Rapport t1 / t2 = {t1 / t2:.2f}")
<<<<<<< HEAD
=======

#Premier_V1(100000007) = True en 1.9327 s
#Premier_V2(100000007) = True en 0.9597 s
#Rapport t1 / t2 = 2.01

'''


def Premier_V3(n):
    """Q6 : teste 2, puis les impairs de 3 à racine(n) inclus."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True

def puissance_mod(a, e, n):
  """Calcule a**e mod n par carrés successifs."""
  resultat = 1
  a = a % n
  while e > 0:
    if e % 2 == 1:  # e est impair
      resultat = (resultat * a) % n
    a = (a * a) % n  # carré successif modulo n
    e = e // 2  # division entière par 2
  return resultat


def Premier_Fermat(n, k, puiss=puissance_mod):
    """Q9 : renvoie True si n est probablement premier."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    for _ in range(k):
        a = random.randint(2, n - 2)
        if puiss(a, n - 1, n) != 1:
            return False
    return True
'''
# Test temps fermat q10)
def test_temps_fermat(n, k1=10, k2=100):
  """Mesure le temps d'exécution de Premier_Fermat pour deux valeurs de k."""
  debut = time.perf_counter()
  res1 = Premier_Fermat(n, k1)
  t1 = time.perf_counter() - debut

  debut = time.perf_counter()
  res2 = Premier_Fermat(n, k2)
  t2 = time.perf_counter() - debut

  print(f"Premier_Fermat({n}, k={k1}) = {res1} en {t1:.6f} s")
  print(f"Premier_Fermat({n}, k={k2}) = {res2} en {t2:.6f} s")
  if t1 > 0:
    print(f"Rapport t2 / t1 = {t2 / t1:.2f}")


#n = 561
#test_temps_fermat(n, k1=10, k2=1000)


# test Q11 a)
essais = 1000
faux_positifs = 0

for _ in range(essais):
  if Premier_Fermat(56052361, 10):
    faux_positifs += 1

proportion = faux_positifs / essais

#print(f"Faux positifs : {faux_positifs} / {essais}")
#print(f"Proportion : {proportion:.4f} (soit {proportion * 100:.2f} %)")

'''
def decomposer(n):
    if n < 5 or n % 2 == 0:
        raise ValueError("n doit etre >= 5 et impair")

    d = n - 1
    s = 0

    while d % 2 == 0:
        d //= 2
        s += 1

    return (s, d)




def Premier_Miller_Rabin(n, k):
    #Q13
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    if n == 5:
        return True

    s,d = decomposer(n)
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if not (x == 1 or x == n - 1):
            trouve = False
            for _ in range(s - 1):
                x = (x * x) % n
                if x == n - 1:
                    trouve = True
            if not trouve:
                return False
    return True



'''
print(Premier_Miller_Rabin(561, 1000))

essais = 1000

# Q14 : 561 avec k = 10
fp = sum(Premier_Miller_Rabin(561, 10) for _ in range(essais))
print(f"Miller-Rabin, 561, k=10 : {fp} / {essais} faux positifs")

# Un seul tour : l'erreur doit rester inférieure à 1/4
fp1 = sum(Premier_Miller_Rabin(561, 1) for _ in range(essais))
print(f"Miller-Rabin, 561, k=1  : {fp1} / {essais} ({fp1 / essais:.1%})")

# Pour comparer avec Fermat
fpf = sum(Premier_Fermat(561, 10) for _ in range(essais))
print(f"Fermat, 561, k=10       : {fpf} / {essais} faux positifs")
'''


# ~/Documents/but/s102/projet master*❯ uv run src/projet/main.py
<<<<<<< HEAD
=======
# Faux positifs : 898 / 1000
# Proportion : 0.8980 (soit 89.80 %)
>>>>>>> refs/remotes/origin/master
# False
# Miller-Rabin, 561, k=10 : 0 / 1000 faux positifs
# Miller-Rabin, 561, k=1  : 10 / 1000 (1.0%)
# Fermat, 561, k=10       : 3 / 1000 faux positifs
# ~/Documents/but/s102/projet master*❯ uv run src/projet/main.py
<<<<<<< HEAD
=======
# Faux positifs : 924 / 1000
# Proportion : 0.9240 (soit 92.40 %)
>>>>>>> refs/remotes/origin/master
# False
# Miller-Rabin, 561, k=10 : 0 / 1000 faux positifs
# Miller-Rabin, 561, k=1  : 20 / 1000 (2.0%)
# Fermat, 561, k=10       : 3 / 1000 faux positifs
<<<<<<< HEAD



=======
#
#
>>>>>>> refs/remotes/origin/master
# Q15
# fonction generer_premier(nbc, k):
#     répéter :
#         n ← entier aléatoire entre 10^(nbc-1) et 10^nbc - 1
#         si n est pair : n ← n + 1
#         si Premier_Miller_Rabin(n, k) : renvoyer n
<<<<<<< HEAD
=======
#
>>>>>>> refs/remotes/origin/master

# Q16
def generer_premier(nbc, k):
    borne_min = 10 ** (nbc - 1)
<<<<<<< HEAD
    borne_max = 10**nbc - 1
    essais = 0
    while True:
        essais += 1
        n = random.randint(borne_min, borne_max)
        if n % 2 == 0:
            n += 1  # Transforme le chiffre pair en impair pour miller-rabin
        if Premier_Miller_Rabin(n, k):
            return n, essais

# regarder le nb d'essais pour la q21
#p, essais = generer_premier(600, 10)
#print(f"Nombre d'essais : {essais}")


def puissance_naive(a, e, n):
    """Calcule a**e en entier, PUIS prend le modulo."""
    return a**e % n


def Premier_Miller_Rabin_Naif(n, k):
    #Q13
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    if n == 5:
        return True

    s,d = decomposer(n)
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = puissance_naive(a, d, n)
        if not (x == 1 or x == n - 1):
            trouve = False
            for _ in range(s - 1):
                x = (x * x) % n
                if x == n - 1:
                    trouve = True
            if not trouve:
                return False
    return True

'''
for nbc in [10, 100, 600]:
    debut = time.perf_counter()
    p = generer_premier(nbc, 10)
    t = time.perf_counter() - debut
    print(f"nbc = {nbc} : trouvé en {t:.3f} s")
print(p)   # le nombre de 600 chiffres

'''



#Test 22

def generer_premier_avec_essais(nbc, k):
    borne_min = 10 ** (nbc - 1)
    borne_max = 10**nbc - 1
    essais = 0
    while True:
        essais += 1
        n = random.randint(borne_min, borne_max)
        if n % 2 == 0:
            n += 1  # Garde uniquement des candidats impairs
        if Premier_Miller_Rabin(n, k):
            return n, essais


def tester_essais(nbc, k=10, nb_generations=10):
    liste_essais = []
    durees = []

    for _ in range(nb_generations):
        t0 = time.perf_counter()
        _, essais = generer_premier_avec_essais(nbc, k)
        t1 = time.perf_counter()
        liste_essais.append(essais)
        durees.append(t1 - t0)

    moy_essais = sum(liste_essais) / len(liste_essais)
    moy_temps = sum(durees) / len(durees)
    print(
        f"nbc = {nbc:3d} | essais : {liste_essais} | moy essais = {moy_essais:.1f} | moy temps = {moy_temps:.3f} s"
    )


#for taille in (10, 100, 600):
#    tester_essais(taille, k=10, nb_generations=5)


#23
#
PETITS_PREMIERS = (
    3,
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
    61,
    67,
    71,
    73,
    79,
    83,
    89,
    97,
)


def est_divisible_par_petit_premier(n, petits_premiers=PETITS_PREMIERS):
    for p in petits_premiers:
        if n == p:
            return False
        if n % p == 0:
            return True
    return False


def generer_premier_filtre(nbc, k):
    borne_min = 10 ** (nbc - 1)
    borne_max = 10**nbc - 1
    essais = 0
    appels_mr = 0

    while True:
        essais += 1
        n = random.randint(borne_min, borne_max)
        if n % 2 == 0:
            n += 1
        if est_divisible_par_petit_premier(n):
            continue
        appels_mr += 1
        if Premier_Miller_Rabin(n, k):
            return n, essais, appels_mr



# test 23
#

def comparer_filtrage(nbc, k=10, nb_generations=5):
    temps_sans = []
    essais_sans = []
    for _ in range(nb_generations):
        t0 = time.perf_counter()
        _, nb_essais = generer_premier_avec_essais(nbc, k)
        temps_sans.append(time.perf_counter() - t0)
        essais_sans.append(nb_essais)

    temps_avec = []
    essais_avec = []
    mr_avec = []
    for _ in range(nb_generations):
        t0 = time.perf_counter()
        _, nb_essais, nb_mr = generer_premier_filtre(nbc, k)
        temps_avec.append(time.perf_counter() - t0)
        essais_avec.append(nb_essais)
        mr_avec.append(nb_mr)

    print(f"Sans filtre | moy essais = {sum(essais_sans)/nb_generations:.1f} | moy temps = {sum(temps_sans)/nb_generations:.3f} s")
    print(
        f"Avec filtre | moy essais = {sum(essais_avec)/nb_generations:.1f} "
        f"| moy appels MR = {sum(mr_avec)/nb_generations:.1f} "
        f"| moy temps = {sum(temps_avec)/nb_generations:.3f} s"
    )


comparer_filtrage(600, k=10, nb_generations=5)
=======
    borne_max = 10 ** nbc - 1


    while True:
     n = random.randint(borne_min, borne_max)

     if n % 2 == 0:
         n += 1 # Transforme le chiffre pair en impair pour miller-rabin

     if Premier_Miller_Rabin(n, k):
        return n


def generer_premier1(nbc, k=10):
    while True:
        n = random.randint(10 ** (nbc - 1), 10 ** nbc - 1)
        if n % 2 == 0:
            n += 1
        if Premier_Miller_Rabin_naif(n, k):
            return n
>>>>>>> refs/remotes/origin/master
