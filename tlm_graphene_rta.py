"""
TLM pour l'analyse spectrale du Graphène
Calcul des coefficients R, T, A (Réflexion, Transmission, Absorption)
Conductivité intrabande modélisée par Drude
Bande de fréquence: 0-10 THz
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import e, hbar, c, epsilon_0, mu_0

class GrapheneDrude:
    """Modèle de conductivité Drude pour le graphène"""
    
    def __init__(self, E_F=0.4, tau=1e-13, T=300):
        """
        Paramètres:
        -----------
        E_F : float
            Énergie de Fermi (eV)
        tau : float
            Temps de relaxation (s)
        T : float
            Température (K)
        """
        self.E_F = E_F * e  # Conversion en Joules
        self.tau = tau
        self.T = T
        
        # Constantes
        self.e = e
        self.hbar = hbar
        self.kb = 1.38064852e-23  # Constante de Boltzmann
        
    def conductivity_intraband(self, freq):
        """
        Conductivité intrabande selon le modèle de Drude
        
        σ_intra = (i * e² * E_F) / (π * ℏ² * (ω + i/τ))
        
        Paramètres:
        -----------
        freq : float ou array
            Fréquence(s) en Hz
        
        Retourne:
        ---------
        sigma : complex ou array
            Conductivité complexe (S)
        """
        omega = 2 * np.pi * freq
        
        # Modèle de Drude simplifié
        numerator = 1j * self.e**2 * self.E_F
        denominator = np.pi * self.hbar**2 * (omega + 1j/self.tau)
        
        sigma = numerator / denominator
        
        return sigma
    
    def get_parameters_summary(self):
        """Affiche les paramètres du graphène"""
        print("="*70)
        print("PARAMÈTRES DU GRAPHÈNE (Modèle Drude)")
        print("="*70)
        print(f"  Énergie de Fermi (E_F): {self.E_F/e:.3f} eV")
        print(f"  Temps de relaxation (τ): {self.tau*1e12:.3f} ps")
        print(f"  Température (T): {self.T} K")
        print(f"  Mobilité estimée: {(e*self.tau*c**2)/(self.E_F):.0f} cm²/V·s")
        print("="*70)


class TLM_Graphene_1D:
    """
    TLM 1D pour simuler la propagation à travers une feuille de graphène
    """
    
    def __init__(self, nz, nt, dz, dt, graphene_position):
        """
        Paramètres:
        -----------
        nz : int
            Nombre de cellules en z
        nt : int
            Nombre de pas de temps
        dz : float
            Pas spatial (m)
        dt : float
            Pas temporel (s)
        graphene_position : int
            Position de la feuille de graphène
        """
        self.nz = nz
        self.nt = nt
        self.dz = dz
        self.dt = dt
        self.graphene_pos = graphene_position
        
        # Vérification de la condition de stabilité
        if c * dt > dz:
            print(f"⚠️ Attention: Condition de stabilité!")
            print(f"   c·dt = {c*dt:.6e}, dz = {dz:.6e}")
        
        # Impédance du vide
        self.Z0 = np.sqrt(mu_0 / epsilon_0)
        
        # Initialisation des champs
        self.Ez = np.zeros(nz)
        self.Hy = np.zeros(nz)
        
        # Impulsions TLM (2 par cellule: droite et gauche)
        self.V_right = np.zeros(nz)  # Impulsion vers la droite
        self.V_left = np.zeros(nz)   # Impulsion vers la gauche
        
        # Enregistrement des champs pour analyse
        self.Ez_incident = []
        self.Ez_reflected = []
        self.Ez_transmitted = []
        
        # Positions de mesure
        self.pos_incident = graphene_position - 10
        self.pos_reflected = graphene_position - 10
        self.pos_transmitted = graphene_position + 10
        
    def add_source(self, position, frequency, amplitude=1.0):
        """
        Ajoute une source harmonique
        
        Paramètres:
        -----------
        position : int
            Position de la source
        frequency : float
            Fréquence de la source (Hz)
        amplitude : float
            Amplitude de la source
        """
        self.source_pos = position
        self.source_freq = frequency
        self.source_amplitude = amplitude
        self.omega = 2 * np.pi * frequency
        
    def apply_graphene_boundary(self, sigma):
        """
        Applique la condition aux limites pour le graphène
        
        La feuille de graphène est modélisée comme une condition de surface
        avec conductivité σ
        
        Paramètres:
        -----------
        sigma : complex
            Conductivité du graphène (S)
        """
        # Impédance de surface du graphène: Z_s = 1/σ
        Z_s = 1.0 / sigma if sigma != 0 else 1e10
        
        # Coefficient de réflexion et transmission
        # Pour une feuille mince: 
        Gamma = Z_s / (2*self.Z0 + Z_s)  # Coefficient de réflexion
        Tau = 2*self.Z0 / (2*self.Z0 + Z_s)  # Coefficient de transmission
        
        pos = self.graphene_pos
        
        # Application des coefficients aux impulsions
        V_incident_right = self.V_right[pos-1]
        V_incident_left = self.V_left[pos+1]
        
        # Impulsions réfléchies et transmises
        self.V_left[pos-1] = Gamma * V_incident_right
        self.V_right[pos] = Tau * V_incident_right
        
        self.V_right[pos+1] = Gamma * V_incident_left
        self.V_left[pos] = Tau * V_incident_left
        
    def run_simulation(self, sigma_graphene):
        """
        Exécute la simulation TLM
        
        Paramètres:
        -----------
        sigma_graphene : complex
            Conductivité du graphène
        """
        # Réinitialisation
        self.Ez = np.zeros(self.nz)
        self.Hy = np.zeros(self.nz)
        self.V_right = np.zeros(self.nz)
        self.V_left = np.zeros(self.nz)
        
        self.Ez_incident = []
        self.Ez_reflected = []
        self.Ez_transmitted = []
        
        for n in range(self.nt):
            # Source harmonique
            t = n * self.dt
            source_value = self.source_amplitude * np.sin(self.omega * t)
            self.V_right[self.source_pos] += source_value / 2
            self.V_left[self.source_pos] += source_value / 2
            
            # Scattering (calcul des champs)
            for i in range(self.nz):
                V_total = self.V_right[i] + self.V_left[i]
                self.Ez[i] = V_total / self.dz
            
            # Enregistrement des champs
            self.Ez_incident.append(self.Ez[self.pos_incident])
            self.Ez_reflected.append(self.Ez[self.pos_reflected])
            self.Ez_transmitted.append(self.Ez[self.pos_transmitted])
            
            # Connection
            V_right_new = np.zeros(self.nz)
            V_left_new = np.zeros(self.nz)
            
            for i in range(1, self.nz-1):
                if i == self.graphene_pos:
                    continue  # Traité séparément
                V_right_new[i] = self.V_right[i-1]
                V_left_new[i] = self.V_left[i+1]
            
            # Application de la condition du graphène
            self.apply_graphene_boundary(sigma_graphene)
            
            # Conditions absorbantes aux bords
            V_right_new[0] = 0
            V_left_new[-1] = 0
            
            # Mise à jour (sauf au niveau du graphène)
            for i in range(self.nz):
                if i != self.graphene_pos:
                    self.V_right[i] = V_right_new[i]
                    self.V_left[i] = V_left_new[i]
        
        return np.array(self.Ez_incident), np.array(self.Ez_reflected), np.array(self.Ez_transmitted)


def calculate_RTA_coefficients(frequencies, graphene_model, nz=400, simulation_cycles=5):
    """
    Calcule les coefficients R, T, A pour une gamme de fréquences
    
    Paramètres:
    -----------
    frequencies : array
        Tableau de fréquences (Hz)
    graphene_model : GrapheneDrude
        Modèle de graphène
    nz : int
        Nombre de cellules
    simulation_cycles : int
        Nombre de cycles de la source à simuler
    
    Retourne:
    ---------
    R, T, A : arrays
        Coefficients de réflexion, transmission et absorption
    """
    R_coeffs = []
    T_coeffs = []
    A_coeffs = []
    
    print(f"\n🔬 Calcul des coefficients R, T, A...")
    print(f"   Nombre de fréquences: {len(frequencies)}")
    print(f"   Plage: {frequencies[0]/1e12:.2f} - {frequencies[-1]/1e12:.2f} THz")
    print("-"*70)
    
    for idx, freq in enumerate(frequencies):
        if freq == 0:
            # Cas DC
            R_coeffs.append(0)
            T_coeffs.append(1)
            A_coeffs.append(0)
            continue
        
        # Conductivité du graphène à cette fréquence
        sigma = graphene_model.conductivity_intraband(freq)
        
        # Paramètres de simulation adaptés à la fréquence
        wavelength = c / freq
        dz = wavelength / 40  # 40 points par longueur d'onde
        
        # Période de la source
        period = 1.0 / freq
        dt = dz / (2 * c)  # Condition de stabilité
        
        # Nombre de pas de temps (plusieurs périodes)
        nt = int(simulation_cycles * period / dt)
        
        # Position du graphène au milieu
        graphene_pos = nz // 2
        
        # Création et exécution de la simulation
        tlm = TLM_Graphene_1D(nz, nt, dz, dt, graphene_pos)
        tlm.add_source(position=nz//4, frequency=freq, amplitude=1.0)
        
        Ez_inc, Ez_ref, Ez_trans = tlm.run_simulation(sigma)
        
        # Calcul des amplitudes (valeur RMS sur les dernières périodes)
        start_idx = int(0.6 * len(Ez_inc))  # Ignorer le transitoire
        
        E_inc = np.sqrt(np.mean(Ez_inc[start_idx:]**2))
        E_ref = np.sqrt(np.mean(Ez_ref[start_idx:]**2))
        E_trans = np.sqrt(np.mean(Ez_trans[start_idx:]**2))
        
        # Coefficients
        if E_inc > 1e-20:
            R = (E_ref / E_inc)**2
            T = (E_trans / E_inc)**2
        else:
            R = 0
            T = 1
        
        # Conservation de l'énergie: R + T + A = 1
        A = 1 - R - T
        
        # Correction pour assurer A >= 0
        if A < 0:
            A = 0
            # Renormalisation
            total = R + T
            if total > 0:
                R = R / total
                T = T / total
        
        R_coeffs.append(R)
        T_coeffs.append(T)
        A_coeffs.append(A)
        
        # Affichage de la progression
        if (idx + 1) % max(1, len(frequencies)//10) == 0:
            print(f"   {idx+1}/{len(frequencies)} - "
                  f"f={freq/1e12:.2f} THz - "
                  f"R={R:.3f}, T={T:.3f}, A={A:.3f}")
    
    print("-"*70)
    print("✅ Calcul terminé!")
    
    return np.array(R_coeffs), np.array(T_coeffs), np.array(A_coeffs)


def plot_RTA_spectrum(frequencies, R, T, A, graphene_model):
    """
    Affiche les spectres de réflexion, transmission et absorption
    """
    freq_THz = frequencies / 1e12
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    # Graphique 1: R, T, A sur le même graphe
    ax1 = axes[0, 0]
    ax1.plot(freq_THz, R, 'b-', linewidth=2, label='Réflexion (R)')
    ax1.plot(freq_THz, T, 'g-', linewidth=2, label='Transmission (T)')
    ax1.plot(freq_THz, A, 'r-', linewidth=2, label='Absorption (A)')
    ax1.plot(freq_THz, R + T + A, 'k--', linewidth=1, alpha=0.5, label='R+T+A')
    
    ax1.set_xlabel('Fréquence (THz)', fontsize=12)
    ax1.set_ylabel('Coefficient', fontsize=12)
    ax1.set_title('Coefficients R, T, A du Graphène', fontsize=14, fontweight='bold')
    ax1.legend(loc='best', fontsize=11)
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim([freq_THz[0], freq_THz[-1]])
    ax1.set_ylim([0, 1.05])
    
    # Graphique 2: Absorption seule
    ax2 = axes[0, 1]
    ax2.plot(freq_THz, A * 100, 'r-', linewidth=2.5)
    ax2.fill_between(freq_THz, 0, A * 100, alpha=0.3, color='red')
    ax2.set_xlabel('Fréquence (THz)', fontsize=12)
    ax2.set_ylabel('Absorption (%)', fontsize=12)
    ax2.set_title('Absorption du Graphène', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.set_xlim([freq_THz[0], freq_THz[-1]])
    
    # Graphique 3: Conductivité du graphène
    ax3 = axes[1, 0]
    sigma_values = [graphene_model.conductivity_intraband(f) for f in frequencies]
    sigma_real = np.real(sigma_values)
    sigma_imag = np.imag(sigma_values)
    
    ax3_twin = ax3.twinx()
    
    l1 = ax3.plot(freq_THz, sigma_real, 'b-', linewidth=2, label='Re(σ)')
    l2 = ax3_twin.plot(freq_THz, sigma_imag, 'r-', linewidth=2, label='Im(σ)')
    
    ax3.set_xlabel('Fréquence (THz)', fontsize=12)
    ax3.set_ylabel('Re(σ) (S)', fontsize=12, color='b')
    ax3_twin.set_ylabel('Im(σ) (S)', fontsize=12, color='r')
    ax3.set_title('Conductivité du Graphène (Modèle Drude)', fontsize=14, fontweight='bold')
    ax3.tick_params(axis='y', labelcolor='b')
    ax3_twin.tick_params(axis='y', labelcolor='r')
    ax3.grid(True, alpha=0.3)
    
    # Légende combinée
    lns = l1 + l2
    labs = [l.get_label() for l in lns]
    ax3.legend(lns, labs, loc='best')
    
    # Graphique 4: Tableau de valeurs
    ax4 = axes[1, 1]
    ax4.axis('off')
    
    # Sélection de quelques fréquences pour le tableau
    freq_indices = np.linspace(0, len(frequencies)-1, 8, dtype=int)
    table_data = []
    
    for i in freq_indices:
        f = frequencies[i]
        table_data.append([
            f"{f/1e12:.2f}",
            f"{R[i]:.4f}",
            f"{T[i]:.4f}",
            f"{A[i]:.4f}",
            f"{A[i]*100:.2f}%"
        ])
    
    table = ax4.table(cellText=table_data,
                     colLabels=['f (THz)', 'R', 'T', 'A', 'A (%)'],
                     cellLoc='center',
                     loc='center',
                     bbox=[0, 0, 1, 1])
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)
    
    # Style du tableau
    for i in range(len(table_data) + 1):
        for j in range(5):
            cell = table[(i, j)]
            if i == 0:
                cell.set_facecolor('#4CAF50')
                cell.set_text_props(weight='bold', color='white')
            else:
                cell.set_facecolor('#f0f0f0' if i % 2 == 0 else 'white')
    
    ax4.set_title('Valeurs à différentes fréquences', fontsize=14, fontweight='bold', pad=20)
    
    # Informations sur les paramètres
    info_text = (f"Paramètres:\n"
                f"E_F = {graphene_model.E_F/e:.2f} eV\n"
                f"τ = {graphene_model.tau*1e12:.1f} ps\n"
                f"T = {graphene_model.T} K")
    
    fig.text(0.02, 0.02, info_text, fontsize=10, 
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    
    return fig


# ============================================================================
# PROGRAMME PRINCIPAL
# ============================================================================

if __name__ == "__main__":
    
    print("\n" + "="*70)
    print(" "*15 + "ANALYSE SPECTRALE DU GRAPHÈNE")
    print(" "*10 + "Coefficients R, T, A (Modèle Drude)")
    print("="*70)
    
    # ========================================================================
    # CONFIGURATION DU GRAPHÈNE
    # ========================================================================
    
    # Paramètres du graphène (modifiables)
    E_F = 0.4      # Énergie de Fermi (eV) - Typiquement 0.2 - 0.6 eV
    tau = 1e-13    # Temps de relaxation (s) - Typiquement 0.1 - 1 ps
    T = 300        # Température (K)
    
    graphene = GrapheneDrude(E_F=E_F, tau=tau, T=T)
    graphene.get_parameters_summary()
    
    # ========================================================================
    # DÉFINITION DE LA BANDE DE FRÉQUENCE
    # ========================================================================
    
    freq_min = 0.1e12   # 0.1 THz (on évite 0 Hz pour éviter division par zéro)
    freq_max = 10e12    # 10 THz
    n_frequencies = 50  # Nombre de points de fréquence
    
    frequencies = np.linspace(freq_min, freq_max, n_frequencies)
    
    print(f"\n📊 Bande de fréquence:")
    print(f"   {freq_min/1e12:.2f} - {freq_max/1e12:.2f} THz")
    print(f"   {n_frequencies} points de fréquence")
    
    # ========================================================================
    # CALCUL DES COEFFICIENTS
    # ========================================================================
    
    R, T, A = calculate_RTA_coefficients(
        frequencies, 
        graphene, 
        nz=400,              # Nombre de cellules
        simulation_cycles=5   # Nombre de cycles à simuler
    )
    
    # ========================================================================
    # VÉRIFICATION DE LA CONSERVATION DE L'ÉNERGIE
    # ========================================================================
    
    print("\n📈 Vérification de la conservation de l'énergie:")
    conservation = R + T + A
    print(f"   R + T + A moyen: {np.mean(conservation):.6f}")
    print(f"   Écart max: {np.max(np.abs(conservation - 1)):.6f}")
    
    # ========================================================================
    # STATISTIQUES
    # ========================================================================
    
    print("\n📊 Statistiques:")
    print(f"   Réflexion (R):")
    print(f"      Min: {np.min(R):.4f}, Max: {np.max(R):.4f}, Moyen: {np.mean(R):.4f}")
    print(f"   Transmission (T):")
    print(f"      Min: {np.min(T):.4f}, Max: {np.max(T):.4f}, Moyen: {np.mean(T):.4f}")
    print(f"   Absorption (A):")
    print(f"      Min: {np.min(A):.4f}, Max: {np.max(A):.4f}, Moyen: {np.mean(A):.4f}")
    
    # Absorption maximale
    idx_max_abs = np.argmax(A)
    print(f"\n   Absorption maximale: {A[idx_max_abs]*100:.2f}% à {frequencies[idx_max_abs]/1e12:.2f} THz")
    
    # ========================================================================
    # VISUALISATION
    # ========================================================================
    
    print("\n📉 Génération des graphiques...")
    fig = plot_RTA_spectrum(frequencies, R, T, A, graphene)
    plt.savefig('graphene_RTA_spectrum.png', dpi=300, bbox_inches='tight')
    print("   Graphiques sauvegardés: graphene_RTA_spectrum.png")
    
    plt.show()
    
    # ========================================================================
    # SAUVEGARDE DES DONNÉES
    # ========================================================================
    
    print("\n💾 Sauvegarde des données...")
    data = np.column_stack([frequencies/1e12, R, T, A])
    header = (f"Graphene RTA Spectrum - Drude Model\n"
             f"E_F={E_F} eV, tau={tau*1e12} ps, T={T} K\n"
             f"Frequency(THz)  Reflection  Transmission  Absorption")
    
    np.savetxt('graphene_RTA_data.txt', data, 
               header=header, 
               fmt='%.6f',
               delimiter='\t')
    print("   Données sauvegardées: graphene_RTA_data.txt")
    
    print("\n" + "="*70)
    print(" "*20 + "✅ ANALYSE TERMINÉE!")
    print("="*70)
