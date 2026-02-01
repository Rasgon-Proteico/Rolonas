#----Me Gustas Natural: Eladio Carrión----
#----Lyrics adaptadas al flow----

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

YELLOW = "\033[38;2;245;245;36m"    # Chorus Principal
BLUE = "\033[94m"                   # Ad-libs / Bridge
PURPLE = "\033[35m"                 # Parte "Natural"
CYAN = "\033[96m"                   # Intro / Versos chill
WHITE = rgb(0, 255, 65)                  # Rap Flow

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def escribir(texto, velocidad=0.06, pausa_final=0.4, color=WHITE, estilo=""):
    sys.stdout.write(estilo + color)
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidad)
    sys.stdout.write(RESET + "\n")
    time.sleep(pausa_final)

def banner():
    print(f"{CYAN}╔═══════════════════════════════════════╗{RESET}")
    print(f"{CYAN}║ {BOLD}♪ NOW PLAYING: {WHITE}Me Gustas Natural    {CYAN}║{RESET}")
    print(f"{CYAN}╚═══════════════════════════════════════╝{RESET}\n")

def coro_principal():
    """Bloque del coro 'Te ves tan linda'"""
    escribir("Te ve' tan linda cuando te levanta'", velocidad=0.06, pausa_final=0.2, color=YELLOW)
    escribir("Cómo lo hace, yo no sé, yo no sé", velocidad=0.05, pausa_final=0.2, color=YELLOW)
    escribir("5'2, pero ese culo aguanta", velocidad=0.06, pausa_final=0.2, color=YELLOW)
    escribir("Cómo lo hace, yo no sé, yo no sé", velocidad=0.05, pausa_final=0.8, color=YELLOW)

def bloque_natural():
    """Bloque 'Tú me gustas natural'"""
    escribir("Tú me gusta' natural", velocidad=0.07, pausa_final=0.2, color=PURPLE)
    escribir("Acaba' de levantar, sin maquillar", velocidad=0.06, pausa_final=0.2, color=PURPLE)
    escribir("Ya yo no me tengo que empastillar", velocidad=0.05, pausa_final=0.1, color=PURPLE)
    escribir("Para sentirme en las nube'", velocidad=0.06, pausa_final=0.4, color=PURPLE)
    
    escribir("Nunca en baja, la nota me sube", velocidad=0.05, pausa_final=0.2, color=PURPLE)
    escribir("Trépate encima de mí pa' que sude'", velocidad=0.05, pausa_final=0.2, color=PURPLE)
    escribir("Si quiere' verme, llámame, no dude', no", velocidad=0.05, pausa_final=0.1, color=PURPLE)
    escribir(f"No, no lo dude', {ITALIC}yeah{RESET}", velocidad=0.06, pausa_final=1.0, color=PURPLE)

def bridge_baby():
    """El puente melódico"""
    escribir("Baby, yo ya no sé estar sin ti (yeah, yeah)", velocidad=0.06, pausa_final=0.3, color=BLUE)
    escribir("Cómo bota', es una fantasy (yeah, yeah)", velocidad=0.06, pausa_final=0.8, color=BLUE)

def main():
    limpiar()
    banner()
    


    # --- INTRO ---
    time.sleep(0.5)
    escribir("Ella sí 'tá pa' mí, te dibujo un mapa, sí", velocidad=0.06, pausa_final=0.3, color=CYAN)
    escribir("Siempre le llega a mi apa' sin", velocidad=0.06, pausa_final=0.3, color=CYAN)
    escribir("White tee, las pantys y las taxi mid", velocidad=0.05, pausa_final=0.8, color=CYAN)
    
    escribir("Mi mayor deseo es verte feli'", velocidad=0.07, pausa_final=0.5, color=CYAN)
    escribir("Esa cara linda la hizo Maybelline", velocidad=0.06, pausa_final=0.5, color=CYAN)
    escribir("Te arregla' bien, no te voy a mentir", velocidad=0.06, pausa_final=0.2, color=CYAN)
    escribir(f"Pero me encanta cuando te vas a dormir, {ITALIC}yeah{RESET}", velocidad=0.06, pausa_final=1.0, color=CYAN)

    # --- CORO 1 ---
    print("")
    coro_principal()

    # --- VERSO NATURAL ---
    print("")
    bloque_natural()

    # --- BRIDGE ---
    print("")
    bridge_baby()

    # --- VERSO RAP (FLOW RÁPIDO) ---
    print("")
    # Aquí aceleramos el texto (velocidad más baja)
    escribir("Ese culo me mata", velocidad=0.05, pausa_final=0.1, color=WHITE, estilo=BOLD)
    escribir("Se lo como en cuatro pata'", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Me da el tiempo como Mbaka", velocidad=0.04, pausa_final=0.1, color=WHITE)
    escribir("Un minuto, ella se empapa", velocidad=0.05, pausa_final=0.8, color=WHITE)
    
    escribir(f"{DIM}Tú, uh-uh, uh-uh, yeah{RESET}", velocidad=0.08, pausa_final=0.5, color=DIM)

    escribir("Tiene' to' lo que yo quiero", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Teta' grande', culo a juego", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Pegajosa, caramelo", velocidad=0.06, pausa_final=0.8, color=WHITE)

    escribir(f"{DIM}Uh-uh, uh-uh, uh-uh, yeah{RESET}", velocidad=0.08, pausa_final=0.5, color=DIM)

    escribir("'Tas más buena cada día", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Yo te quiero to' los día'", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir(f"Ni hoy se presta ni se fía, {ITALIC}yeah, yeah{RESET}", velocidad=0.05, pausa_final=1.5, color=WHITE)

    # --- CORO 2 ---
    print("")
    coro_principal()

    # --- VERSO NATURAL 2 ---
    print("")
    bloque_natural()

    # --- OUTRO ---
    print("")
    bridge_baby()
    
    # Repetición final del bridge
    escribir("Baby, yo ya no sé estar sin ti (yeah, yeah)", velocidad=0.07, pausa_final=0.5, color=BLUE)
    escribir("Como bota', es una fantasy (yeah, yeah)", velocidad=0.08, pausa_final=2.0, color=BLUE)

    print(f"\n{DIM}----  Eladio Carrión  ----{RESET}")

if __name__ == "__main__":
    main()
