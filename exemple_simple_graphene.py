"""
EXEMPLE SIMPLE - Graphène TLM
Calcul rapide des coefficients R, T, A
"""

import numpy as np
import matplotlib.pyplot as plt
from tlm_graphene_rta import GrapheneDrude, calculate_RTA_coefficients, plot_RTA_spectrum

# ============================================================================
# CONFIGURATION SIMPLE
# ============================================================================

print("\n" + "="*70)
print(" "*20 + "EXEMPLE SIMPLE - GRAPHÈNE")
print("="*70)

# 1. Définir les paramètres du graphène
E_F = 0.4      # Énergie de Fermi en eV (typique: 0.2-0.6 eV)
tau = 1e-13    # Temps de relaxation en secondes (0.1 ps)
T = 300        # Température en Kelvin

print(f"\n📋 Paramètres du graphène:")
print(f"   E_F = {E_F} eV")
print(f"   τ = {tau*1e12} ps")
print(f"   T = {T} K")

# 2. Créer le modèle de graphène
graphene = GrapheneDrude(E_F=E_F, tau=tau, T=T)

# 3. Définir la bande de fréquence (0.1 à 10 THz)
frequencies = np.linspace(0.1e12, 10e12, 30)  # 30 points de fréquence

print(f"\n📊 Bande de fréquence: 0.1 - 10 THz ({len(frequencies)} points)")

# 4. Calculer R, T, A
print("\n🔬 Calcul en cours...")
R, T, A = calculate_RTA_coefficients(frequencies, graphene, nz=300, simulation_cycles=4)

# 5. Afficher quelques résultats
print("\n" + "="*70)
print("RÉSULTATS")
print("="*70)

freq_THz = frequencies / 1e12

print(f"\n{'Fréquence (THz)':<20} {'R':<10} {'T':<10} {'A':<10} {'A (%)':<10}")
print("-"*70)

# Afficher quelques valeurs
indices = [0, len(frequencies)//4, len(frequencies)//2, 3*len(frequencies)//4, -1]
for i in indices:
    print(f"{freq_THz[i]:<20.2f} {R[i]:<10.4f} {T[i]:<10.4f} {A[i]:<10.4f} {A[i]*100:<10.2f}")

# Statistiques
print("\n" + "="*70)
print("STATISTIQUES")
print("="*70)
print(f"\nAbsorption moyenne: {np.mean(A)*100:.2f}%")
print(f"Absorption maximale: {np.max(A)*100:.2f}% à {freq_THz[np.argmax(A)]:.2f} THz")
print(f"Absorption minimale: {np.min(A)*100:.2f}% à {freq_THz[np.argmin(A)]:.2f} THz")

print(f"\nTransmission moyenne: {np.mean(T)*100:.2f}%")
print(f"Réflexion moyenne: {np.mean(R)*100:.2f}%")

# Vérification conservation
conservation = R + T + A
print(f"\nConservation (R+T+A): {np.mean(conservation):.6f} (doit être ≈ 1.0)")

# 6. Visualisation
print("\n📊 Génération des graphiques...")
fig = plot_RTA_spectrum(frequencies, R, T, A, graphene)
plt.savefig('exemple_simple_graphene.png', dpi=200, bbox_inches='tight')
print("✅ Graphique sauvegardé: exemple_simple_graphene.png")

plt.show()

print("\n" + "="*70)
print(" "*25 + "✅ TERMINÉ!")
print("="*70)

# ============================================================================
# POUR MODIFIER LES PARAMÈTRES:
# ============================================================================
# 
# 1. Changer E_F pour étudier l'effet du dopage:
#    E_F = 0.2  # Faible dopage
#    E_F = 0.6  # Fort dopage
#
# 2. Changer tau pour étudier l'effet de la qualité:
#    tau = 0.5e-13  # 0.05 ps - graphène avec défauts
#    tau = 5e-13    # 0.5 ps - graphène haute qualité
#
# 3. Changer la bande de fréquence:
#    frequencies = np.linspace(0.5e12, 5e12, 20)  # Focus sur 0.5-5 THz
#
# 4. Améliorer la précision (plus lent):
#    nz = 500           # Plus de cellules spatiales
#    simulation_cycles = 8  # Plus de cycles
# ============================================================================
