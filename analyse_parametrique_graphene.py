"""
Analyse Paramétrique du Graphène
Étude de l'influence de E_F et τ sur les coefficients R, T, A
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import e, hbar, c
import sys

# Import du module principal
try:
    from tlm_graphene_rta import GrapheneDrude, calculate_RTA_coefficients
except ImportError:
    print("Erreur: Impossible d'importer tlm_graphene_rta.py")
    print("Assurez-vous que le fichier est dans le même dossier")
    sys.exit(1)


def analyse_variation_EF():
    """
    Analyse l'influence de l'énergie de Fermi E_F
    """
    print("\n" + "="*70)
    print(" "*15 + "ANALYSE: Variation de E_F")
    print("="*70)
    
    # Paramètres fixes
    tau = 1e-13  # 0.1 ps
    frequencies = np.linspace(0.5e12, 10e12, 30)
    
    # Variation de E_F
    E_F_values = [0.2, 0.4, 0.6, 0.8]  # eV
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    colors = ['blue', 'green', 'red', 'purple']
    
    for idx, E_F in enumerate(E_F_values):
        print(f"\n📊 Calcul pour E_F = {E_F} eV...")
        
        graphene = GrapheneDrude(E_F=E_F, tau=tau, T=300)
        R, T, A = calculate_RTA_coefficients(frequencies, graphene, nz=300, simulation_cycles=4)
        
        freq_THz = frequencies / 1e12
        color = colors[idx]
        label = f'E_F = {E_F} eV'
        
        # Réflexion
        axes[0, 0].plot(freq_THz, R, color=color, linewidth=2, label=label)
        
        # Transmission
        axes[0, 1].plot(freq_THz, T, color=color, linewidth=2, label=label)
        
        # Absorption
        axes[1, 0].plot(freq_THz, A, color=color, linewidth=2, label=label)
        
        # Absorption en %
        axes[1, 1].plot(freq_THz, A*100, color=color, linewidth=2, label=label)
    
    # Configuration des graphiques
    axes[0, 0].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[0, 0].set_ylabel('Réflexion (R)', fontsize=12)
    axes[0, 0].set_title('Réflexion vs E_F', fontsize=14, fontweight='bold')
    axes[0, 0].legend(loc='best')
    axes[0, 0].grid(True, alpha=0.3)
    
    axes[0, 1].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[0, 1].set_ylabel('Transmission (T)', fontsize=12)
    axes[0, 1].set_title('Transmission vs E_F', fontsize=14, fontweight='bold')
    axes[0, 1].legend(loc='best')
    axes[0, 1].grid(True, alpha=0.3)
    
    axes[1, 0].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[1, 0].set_ylabel('Absorption (A)', fontsize=12)
    axes[1, 0].set_title('Absorption vs E_F', fontsize=14, fontweight='bold')
    axes[1, 0].legend(loc='best')
    axes[1, 0].grid(True, alpha=0.3)
    
    axes[1, 1].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[1, 1].set_ylabel('Absorption (%)', fontsize=12)
    axes[1, 1].set_title('Absorption vs E_F', fontsize=14, fontweight='bold')
    axes[1, 1].legend(loc='best')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.suptitle(f'Influence de l\'Énergie de Fermi (τ = {tau*1e12:.1f} ps)', 
                 fontsize=16, fontweight='bold', y=0.995)
    
    plt.tight_layout()
    plt.savefig('graphene_parametric_EF.png', dpi=300, bbox_inches='tight')
    print("\n✅ Graphiques sauvegardés: graphene_parametric_EF.png")
    
    plt.show()


def analyse_variation_tau():
    """
    Analyse l'influence du temps de relaxation τ
    """
    print("\n" + "="*70)
    print(" "*15 + "ANALYSE: Variation de τ")
    print("="*70)
    
    # Paramètres fixes
    E_F = 0.4  # eV
    frequencies = np.linspace(0.5e12, 10e12, 30)
    
    # Variation de τ
    tau_values = [0.5e-13, 1e-13, 2e-13, 5e-13]  # ps
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    colors = ['blue', 'green', 'red', 'purple']
    
    for idx, tau in enumerate(tau_values):
        print(f"\n📊 Calcul pour τ = {tau*1e12:.1f} ps...")
        
        graphene = GrapheneDrude(E_F=E_F, tau=tau, T=300)
        R, T, A = calculate_RTA_coefficients(frequencies, graphene, nz=300, simulation_cycles=4)
        
        freq_THz = frequencies / 1e12
        color = colors[idx]
        label = f'τ = {tau*1e12:.1f} ps'
        
        # Réflexion
        axes[0, 0].plot(freq_THz, R, color=color, linewidth=2, label=label)
        
        # Transmission
        axes[0, 1].plot(freq_THz, T, color=color, linewidth=2, label=label)
        
        # Absorption
        axes[1, 0].plot(freq_THz, A, color=color, linewidth=2, label=label)
        
        # Absorption en %
        axes[1, 1].plot(freq_THz, A*100, color=color, linewidth=2, label=label)
    
    # Configuration des graphiques
    axes[0, 0].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[0, 0].set_ylabel('Réflexion (R)', fontsize=12)
    axes[0, 0].set_title('Réflexion vs τ', fontsize=14, fontweight='bold')
    axes[0, 0].legend(loc='best')
    axes[0, 0].grid(True, alpha=0.3)
    
    axes[0, 1].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[0, 1].set_ylabel('Transmission (T)', fontsize=12)
    axes[0, 1].set_title('Transmission vs τ', fontsize=14, fontweight='bold')
    axes[0, 1].legend(loc='best')
    axes[0, 1].grid(True, alpha=0.3)
    
    axes[1, 0].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[1, 0].set_ylabel('Absorption (A)', fontsize=12)
    axes[1, 0].set_title('Absorption vs τ', fontsize=14, fontweight='bold')
    axes[1, 0].legend(loc='best')
    axes[1, 0].grid(True, alpha=0.3)
    
    axes[1, 1].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[1, 1].set_ylabel('Absorption (%)', fontsize=12)
    axes[1, 1].set_title('Absorption vs τ', fontsize=14, fontweight='bold')
    axes[1, 1].legend(loc='best')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.suptitle(f'Influence du Temps de Relaxation (E_F = {E_F} eV)', 
                 fontsize=16, fontweight='bold', y=0.995)
    
    plt.tight_layout()
    plt.savefig('graphene_parametric_tau.png', dpi=300, bbox_inches='tight')
    print("\n✅ Graphiques sauvegardés: graphene_parametric_tau.png")
    
    plt.show()


def analyse_carte_2D():
    """
    Crée une carte 2D de l'absorption en fonction de E_F et de la fréquence
    """
    print("\n" + "="*70)
    print(" "*15 + "ANALYSE: Carte 2D Absorption(E_F, f)")
    print("="*70)
    
    # Grille de paramètres
    E_F_values = np.linspace(0.1, 0.8, 15)  # eV
    frequencies = np.linspace(0.5e12, 10e12, 20)  # Hz
    tau = 1e-13  # Fixe à 0.1 ps
    
    # Matrice pour stocker l'absorption
    A_matrix = np.zeros((len(E_F_values), len(frequencies)))
    
    print(f"\n📊 Calcul de la carte 2D...")
    print(f"   Grille: {len(E_F_values)} × {len(frequencies)} = {len(E_F_values)*len(frequencies)} points")
    
    for i, E_F in enumerate(E_F_values):
        print(f"   Progression: {i+1}/{len(E_F_values)} - E_F = {E_F:.2f} eV")
        
        graphene = GrapheneDrude(E_F=E_F, tau=tau, T=300)
        R, T, A = calculate_RTA_coefficients(frequencies, graphene, nz=250, simulation_cycles=3)
        
        A_matrix[i, :] = A
    
    # Création de la carte 2D
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # Carte d'absorption
    freq_THz = frequencies / 1e12
    
    im1 = axes[0].contourf(freq_THz, E_F_values, A_matrix * 100, 
                           levels=20, cmap='hot')
    axes[0].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[0].set_ylabel('Énergie de Fermi E_F (eV)', fontsize=12)
    axes[0].set_title('Absorption du Graphène (%)', fontsize=14, fontweight='bold')
    cbar1 = plt.colorbar(im1, ax=axes[0])
    cbar1.set_label('Absorption (%)', fontsize=11)
    
    # Contours
    axes[0].contour(freq_THz, E_F_values, A_matrix * 100, 
                    levels=10, colors='white', linewidths=0.5, alpha=0.5)
    
    # Lignes iso-absorption
    im2 = axes[1].contourf(freq_THz, E_F_values, A_matrix * 100, 
                           levels=[0, 2, 4, 6, 8, 10, 12, 15, 20], 
                           cmap='viridis', extend='max')
    axes[1].set_xlabel('Fréquence (THz)', fontsize=12)
    axes[1].set_ylabel('Énergie de Fermi E_F (eV)', fontsize=12)
    axes[1].set_title('Lignes iso-absorption', fontsize=14, fontweight='bold')
    cbar2 = plt.colorbar(im2, ax=axes[1])
    cbar2.set_label('Absorption (%)', fontsize=11)
    
    plt.suptitle(f'Carte 2D de l\'Absorption (τ = {tau*1e12:.1f} ps)', 
                 fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    plt.savefig('graphene_2D_map.png', dpi=300, bbox_inches='tight')
    print("\n✅ Carte 2D sauvegardée: graphene_2D_map.png")
    
    plt.show()
    
    # Statistiques
    print("\n📈 Statistiques:")
    print(f"   Absorption minimale: {np.min(A_matrix)*100:.2f}%")
    print(f"   Absorption maximale: {np.max(A_matrix)*100:.2f}%")
    print(f"   Absorption moyenne: {np.mean(A_matrix)*100:.2f}%")
    
    # Position de l'absorption maximale
    idx_max = np.unravel_index(np.argmax(A_matrix), A_matrix.shape)
    print(f"   Maximum à: E_F = {E_F_values[idx_max[0]]:.2f} eV, "
          f"f = {frequencies[idx_max[1]]/1e12:.2f} THz")


def menu_principal():
    """Menu principal pour choisir l'analyse"""
    
    print("\n" + "="*70)
    print(" "*15 + "ANALYSE PARAMÉTRIQUE DU GRAPHÈNE")
    print("="*70)
    print("\nChoisissez une analyse:")
    print("\n  1. Influence de l'Énergie de Fermi (E_F)")
    print("  2. Influence du Temps de Relaxation (τ)")
    print("  3. Carte 2D Absorption(E_F, fréquence)")
    print("  4. Toutes les analyses")
    print("  0. Quitter")
    print("\n" + "="*70)
    
    choix = input("\nVotre choix (0-4): ").strip()
    
    if choix == '1':
        analyse_variation_EF()
    elif choix == '2':
        analyse_variation_tau()
    elif choix == '3':
        analyse_carte_2D()
    elif choix == '4':
        print("\n🚀 Exécution de toutes les analyses...\n")
        analyse_variation_EF()
        analyse_variation_tau()
        analyse_carte_2D()
        print("\n✅ Toutes les analyses terminées!")
    elif choix == '0':
        print("\nAu revoir!")
        return
    else:
        print("\n❌ Choix invalide!")
        menu_principal()


if __name__ == "__main__":
    menu_principal()
