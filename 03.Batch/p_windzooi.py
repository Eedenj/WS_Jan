import matplotlib.pyplot as plt
import numpy as np

# --- 1. CONFIGURATIE ---
DATA_MAP = "/home/pi/Weerstation/02.Bestanden/"
WIND_RICHTING_BESTAND = "b_wind_roos.txt"  # Bevat de hoek in graden
WIND_KRACHT_BESTAND = "b_windk.txt"      # Bevat de windkracht in Beaufort
OUTPUT_PATH = DATA_MAP + "wind.png"      # Het pad en de bestandsnaam voor de output PNG

# --- 2. DATA INLEZEN EN PREPAREREN ---

def lees_data():
    """Leest de windhoek in graden en de windkracht uit de bestanden."""
    try:
        # Lees windrichting in graden
        with open(DATA_MAP + WIND_RICHTING_BESTAND, 'r') as f:
            graden_str = f.read().strip()
            
        # Lees windkracht
        with open(DATA_MAP + WIND_KRACHT_BESTAND, 'r') as f:
            kracht_str = f.read().strip()
            
        # Converteer naar numerieke waarden
        windkracht = float(kracht_str)
        windgraden = float(graden_str)
        
        # Converteer graden naar radialen, met 0 op Noord en richting rechtsom
        # (90 - graden) past de oriëntatie aan voor Matplotlib's polaire plot.
        windrichting_rad = np.deg2rad(90 - windgraden)
        
        return windrichting_rad, windkracht, windgraden
        
    except FileNotFoundError:
        print(f"Fout: Bestanden niet gevonden in {DATA_MAP}.")
        return None, None, None
    except ValueError:
        print("Fout: De bestanden moeten alleen numerieke waarden bevatten.")
        return None, None, None

# --- 3. PLOTTEN EN OPSLAAN ---

def genereer_en_sla_windroos_op(radiaal, kracht, graden_label):
    """Genereert de windroos en slaat deze op als PNG."""
    
    if radiaal is None or kracht is None:
        return
        
    # --- Plot Voorbereiding ---
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw={'projection': 'polar'})

    # Configureer de polaire as (windroos)
    ax.set_theta_zero_location("N") # Stel 0-hoek in op Noord
    ax.set_theta_direction(-1)      # Draai de as met de klok mee
    
    # Labeling
    hoek_labels = ['N', 'NO', 'O', 'ZO', 'Z', 'ZW', 'W', 'NW']
    hoek_locaties = np.deg2rad(np.arange(0, 360, 45))
    ax.set_xticks(hoek_locaties)
    ax.set_xticklabels(hoek_labels)
    
    # R-as (Windkracht)
    max_kracht = 12
    r_max = max(max_kracht, kracht + 1)
    ax.set_rlim(0, r_max)
    ax.set_yticks(np.arange(0, r_max, 2))
    ax.set_yticklabels([f'{int(i)} Bft' for i in np.arange(0, r_max, 2)])
    
    # --- De Pijl Plotten ---
    
    kleur = plt.cm.jet(kracht / max_kracht) 
    
    ax.quiver(0, 0, radiaal, kracht, 
              color=kleur, 
              scale=1, 
              scale_units='xy', 
              angles='xy', 
              width=0.015,
              headwidth=3, 
              headlength=5,
              label=f'{graden_label:.1f}° ({kracht:.1f} Bft)')

    # --- Finale Afwerking ---
    ax.set_title(f"Actuele Wind: {graden_label:.1f}° ({kracht:.1f} Bft)", va='bottom', fontsize=14)
    ax.legend(loc='lower center', bbox_to_anchor=(0.5, -0.15))
    ax.grid(True)
    
    # 💥 BELANGRIJK: Opslaan als PNG i.p.v. tonen
    plt.savefig(OUTPUT_PATH, bbox_inches='tight', dpi=300)
    print(f"Windroos succesvol opgeslagen in: {OUTPUT_PATH}")

# --- 4. EXECUTIE ---

if __name__ == "__main__":
    windrichting_rad, windkracht, windgraden = lees_data()
    
    if windrichting_rad is not None:
        genereer_en_sla_windroos_op(windrichting_rad, windkracht, windgraden)