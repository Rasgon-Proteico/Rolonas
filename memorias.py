#----MEMORIAS: Mora ft. Jhayco----
#----Album: Microdosis----

import time
import sys
import os

def rgb(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"
# --- Colores y Estilos ---
RESET = "\033[0m"
BOLD = "\033[1m"
ITALIC = "\033[3m"
DIM = "\033[2m"

# Paleta "Microdosis"
YELLOW = "\033[38;2;245;245;36m"    # Coro (Energía)
CYAN = "\033[96m"                   # Tristeza / Melodía
RED = "\033[91m"                    # Rencor / Jhayco Flow
PURPLE = "\033[35m"                 # Vibe electrónico
WHITE = "\033[97m"                  # Narrativa

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def escribir(texto, velocidad=0.05, pausa_final=0.4, color=WHITE, estilo=""):
    sys.stdout.write(estilo + color)
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidad)
    sys.stdout.write(RESET + "\n")
    time.sleep(pausa_final)

def banner():
    print(f"{PURPLE}╔═══════════════════════════════════════╗{RESET}")
    print(f"{PURPLE}║ {BOLD}♪ NOW PLAYING: {CYAN}MEMORIAS - MORA      {PURPLE}║{RESET}")
    print(f"{PURPLE}╚═══════════════════════════════════════╝{RESET}\n")

def coro():
    """El himno de la canción"""
    print("")
    escribir("Hoy borro tus memorias, tu contacto y to' tus videos", velocidad=0.05, pausa_final=0.2, color=YELLOW, estilo=BOLD)
    escribir("Llegó el final de esta historia, no te arrepientas porque ya no te creo", velocidad=0.045, pausa_final=0.5, color=YELLOW)
    
    escribir("Y hoy borro tus memorias, tu contacto y to' tus videos", velocidad=0.05, pausa_final=0.2, color=YELLOW, estilo=BOLD)
    escribir("Llegó el final de esta historia, no te arrepientas porque ya no te creo", velocidad=0.045, pausa_final=0.8, color=YELLOW)

def main():
    limpiar()
    banner()
    


    # --- INTRO (Melancólica) ---
    time.sleep(1.0)
    escribir("Te lo advertí, que si fallabas yo te iba a hacer llorar", velocidad=0.07, pausa_final=0.8, color=CYAN)
    escribir("Tu corazón es de piedra y tus lágrimas de cristal", velocidad=0.06, pausa_final=0.8, color=CYAN)
    
    escribir("Pasamos de decir 'te extraño' a ser dos extraños", velocidad=0.06, pausa_final=0.5, color=PURPLE)
    escribir("Se derrumbó en minutos lo que construí en dos años", velocidad=0.06, pausa_final=0.5, color=PURPLE)
    
    escribir("Y a veces estaba bien, pero me hacía daño", velocidad=0.05, pausa_final=0.5, color=PURPLE)
    escribir(f"Tú no eres real, baby, {BOLD}tú eres un engaño{RESET}", velocidad=0.06, pausa_final=1.0, color=RED)

    # --- CORO 1 ---
    coro()

    # --- VERSO 1 (Flow Rápido/Agresivo) ---
    print("")
    escribir("Baby, tú eres feka, igual que ese culo", velocidad=0.05, pausa_final=0.1, color=RED)
    escribir("Tienes las tetas real, pero el corazón facturo", velocidad=0.05, pausa_final=0.1, color=RED)
    escribir("De esa vida de mentira yo era lo único puro", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Quédate con la guagua, con las ganas y con el poodle", velocidad=0.045, pausa_final=0.8, color=RED)

    # --- CAMBIO DE FLOW (Melódico) ---
    escribir("A ti yo te di, pero también le di delete", velocidad=0.05, pausa_final=0.2, color=CYAN)
    escribir("A la foto en París", velocidad=0.05, pausa_final=0.5, color=CYAN)
    
    escribir("Y que me cague en la madre el que me vuelva a parir", velocidad=0.04, pausa_final=0.2, color=RED)
    escribir("Por eso bloqueé tu perfil", velocidad=0.05, pausa_final=0.5, color=RED)
    
    escribir("Yo no quería volver, solo escucharte gemir", velocidad=0.06, pausa_final=1.0, color=WHITE)

    # --- PUENTE ---
    print("")
    escribir("Baby, sin mí, tú no luces, aunque prendan las luces", velocidad=0.05, pausa_final=0.2, color=PURPLE)
    escribir("La culpa la tienes tú, por más que me acuses", velocidad=0.05, pausa_final=0.2, color=PURPLE)
    escribir("Tantas excusas que puedes llenar diez autobuses", velocidad=0.045, pausa_final=0.2, color=PURPLE)
    escribir(f"Vas a ver el diablo cuando conmigo te cruces", velocidad=0.05, pausa_final=1.0, color=RED, estilo=BOLD)

    # --- CORO 2 ---
    coro()

    # --- VERSO 2 (Flow Mora) ---
    print("")
    escribir("Y a ti yo te leo, aunque tú seas Piscis", velocidad=0.06, pausa_final=0.2, color=CYAN)
    escribir("Cuando no tenía ni carro te buscaba en bici", velocidad=0.05, pausa_final=0.2, color=CYAN)
    escribir("Pero tú me fallaste y la pusiste easy", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Quédate con toas las Louis Vuitton y con las Yeezy", velocidad=0.05, pausa_final=0.8, color=WHITE)

    escribir("Si quieres, busca a otro cabrón que te lleve de compras", velocidad=0.05, pausa_final=0.2, color=RED)
    escribir("No te vo' a dar mi corazón pa que otra vez lo rompas", velocidad=0.05, pausa_final=0.2, color=RED)
    escribir("Lo menos que tú quieres, tenerme en tu contra", velocidad=0.05, pausa_final=0.2, color=RED)
    escribir(f"Tú no sirves y lo que no sirve, se bota", velocidad=0.06, pausa_final=1.0, color=RED, estilo=BOLD)

    # --- OUTRO REFLEXIVO ---
    print("")
    escribir("Ahora te toca llorar y llorar", velocidad=0.07, pausa_final=0.5, color=CYAN)
    escribir("Cuando me veas con otra es que te vas a acordar", velocidad=0.06, pausa_final=0.5, color=CYAN)
    escribir("Me puedes ver, no tocar, sin tocar", velocidad=0.06, pausa_final=0.5, color=PURPLE)
    escribir(f"Contigo fue que aprendí a nunca perdonar", velocidad=0.06, pausa_final=1.5, color=RED)

    # --- CORO FINAL (Cortado) ---
    print("")
    escribir("Y hoy borro tus memorias, tu contacto y to' tus videos", velocidad=0.05, pausa_final=0.2, color=YELLOW)
    escribir("Llegó el final de esta historia, no te arrepientas porque ya no te creo", velocidad=0.045, pausa_final=0.5, color=YELLOW)
    
    escribir(f"{DIM}Así que hoy borro tus me...{RESET}", velocidad=0.1, pausa_final=1.5, color=YELLOW)
    escribir(f"{BOLD}Ya no te creo.{RESET}", velocidad=0.1, pausa_final=2.0, color=RED)

    print(f"\n{DIM}----  MICRODOSIS  ----{RESET}")

if __name__ == "__main__":
    main()
