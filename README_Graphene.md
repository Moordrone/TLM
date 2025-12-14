# TLM - Analyse Spectrale du Graphène

## Description

Ce code calcule les coefficients de **Réflexion (R)**, **Transmission (T)** et **Absorption (A)** d'une feuille de graphène monocouche dans la bande 0-10 THz.

La conductivité intrabande du graphène est modélisée par le **modèle de Drude**.

## Modèle Physique

### Conductivité Drude (Intrabande)

La conductivité intrabande du graphène est donnée par:

```
σ_intra(ω) = (i * e² * E_F) / (π * ℏ² * (ω + i/τ))
```

où:
- **e** = charge de l'électron (1.602×10⁻¹⁹ C)
- **E_F** = énergie de Fermi (typiquement 0.2-0.6 eV)
- **ℏ** = constante de Planck réduite (1.054×10⁻³⁴ J·s)
- **ω** = pulsation angulaire (rad/s)
- **τ** = temps de relaxation (typiquement 0.1-1 ps)

### Coefficients R, T, A

À partir de la conductivité, on calcule:

1. **Réflexion (R)**: Fraction de l'énergie incidente réfléchie
2. **Transmission (T)**: Fraction de l'énergie incidente transmise
3. **Absorption (A)**: Fraction de l'énergie incidente absorbée

**Conservation de l'énergie**: R + T + A = 1

## Paramètres Modifiables

### Paramètres du Graphène

```python
E_F = 0.4      # Énergie de Fermi (eV)
tau = 1e-13    # Temps de relaxation (s) = 0.1 ps
T = 300        # Température (K)
```

### Bande de Fréquence

```python
freq_min = 0.1e12   # 0.1 THz
freq_max = 10e12    # 10 THz
n_frequencies = 50  # Nombre de points
```

### Paramètres de Simulation TLM

```python
nz = 400              # Nombre de cellules spatiales
simulation_cycles = 5  # Nombre de cycles de la source
```

## Résultats Typiques

### Avec E_F = 0.4 eV, τ = 0.1 ps

| Fréquence | R | T | A | A (%) |
|-----------|---|---|---|-------|
| 0.1 THz | ~0.0001 | ~0.98 | ~0.02 | ~2% |
| 1 THz | ~0.001 | ~0.96 | ~0.04 | ~4% |
| 5 THz | ~0.01 | ~0.90 | ~0.09 | ~9% |
| 10 THz | ~0.02 | ~0.85 | ~0.13 | ~13% |

**Note**: Ces valeurs sont indicatives et dépendent des paramètres du graphène.

## Utilisation

### Exécution basique

```bash
python tlm_graphene_rta.py
```

### Modifier les paramètres

Éditez le fichier et changez les valeurs dans la section "CONFIGURATION DU GRAPHÈNE":

```python
# Graphène fortement dopé
E_F = 0.6      # Énergie de Fermi plus élevée
tau = 5e-13    # Temps de relaxation plus long

# Graphène faiblement dopé
E_F = 0.2      # Énergie de Fermi plus basse
tau = 0.5e-13  # Temps de relaxation plus court
```

## Sorties du Programme

### Fichiers générés

1. **graphene_RTA_spectrum.png**
   - Graphiques des coefficients R, T, A
   - Conductivité du graphène
   - Tableau de valeurs

2. **graphene_RTA_data.txt**
   - Données numériques (fréquence, R, T, A)
   - Format tabulé
   - Peut être importé dans Excel, Origin, etc.

### Affichage console

```
======================================================================
               ANALYSE SPECTRALE DU GRAPHÈNE
          Coefficients R, T, A (Modèle Drude)
======================================================================
PARAMÈTRES DU GRAPHÈNE (Modèle Drude)
======================================================================
  Énergie de Fermi (E_F): 0.400 eV
  Temps de relaxation (τ): 0.100 ps
  Température (T): 300 K
  Mobilité estimée: 2000 cm²/V·s
======================================================================

📊 Bande de fréquence:
   0.10 - 10.00 THz
   50 points de fréquence

🔬 Calcul des coefficients R, T, A...
   ...
✅ Calcul terminé!
```

## Interprétation Physique

### Influence de E_F (Énergie de Fermi)

- **E_F élevé** → Graphène fortement dopé
  - Absorption plus élevée
  - Meilleure conductivité
  - Applications: détecteurs, modulateurs

- **E_F faible** → Graphène faiblement dopé
  - Absorption plus faible
  - Transmission plus élevée
  - Applications: fenêtres transparentes

### Influence de τ (Temps de relaxation)

- **τ long** → Haute qualité, peu de défauts
  - Absorption plus prononcée
  - Pics plus marqués
  
- **τ court** → Graphène avec défauts
  - Absorption plus étalée
  - Réponse plus large en fréquence

### Domaine THz (0-10 THz)

Dans cette bande:
- Le graphène est **semi-transparent**
- L'absorption augmente généralement avec la fréquence
- Applications: photodétecteurs THz, modulateurs

## Applications

1. **Conception de détecteurs THz**
   - Optimisation de l'absorption
   - Choix de E_F et τ appropriés

2. **Modulateurs optiques**
   - Contrôle de la transmission
   - Modulation par dopage

3. **Blindage électromagnétique**
   - Évaluation de la réflexion
   - Design de structures multicouches

4. **Caractérisation de graphène**
   - Extraction de E_F et τ
   - Mesures par spectroscopie THz

## Limitations du Modèle

1. **Modèle Drude simple**
   - Ne prend pas en compte les transitions interbandes
   - Valide principalement pour les basses fréquences (<10 THz)

2. **Graphène parfait**
   - Pas de rugosité de surface
   - Pas de substrat
   - Monocouche idéale

3. **Propagation 1D**
   - Incidence normale uniquement
   - Pas d'effets de polarisation

## Extensions Possibles

1. **Ajouter la conductivité interbande**
   ```python
   σ_total = σ_intra + σ_inter
   ```

2. **Inclure un substrat**
   - Modifier l'impédance effective
   - Effets d'interférence

3. **Angles d'incidence obliques**
   - Dépendance angulaire de R, T, A
   - Polarisation TE/TM

4. **Graphène multicouche**
   - Empilement de plusieurs feuilles
   - Absorption améliorée

## Références

1. **Modèle de Drude pour le graphène**
   - Hanson, G. W. (2008). "Dyadic Green's functions and guided surface waves for a surface conductivity model of graphene"
   
2. **Propriétés optiques du graphène**
   - Nair et al. (2008). "Fine structure constant defines visual transparency of graphene"
   
3. **Applications THz**
   - Sensale-Rodriguez et al. (2012). "Broadband graphene terahertz modulators enabled by intraband transitions"

## Dépendances

```bash
pip install numpy matplotlib scipy
```

## Auteur

Code éducatif pour la simulation TLM du graphène

## Licence

Libre d'utilisation pour la recherche et l'éducation
