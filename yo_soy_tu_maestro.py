#----Yo Soy Tu Maestro: El Bandido----
#----Lyrics adaptadas al timing-----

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

YELLOW= "\033[38;2;245;245;36m"       # Coro / Principal
BLUE = "\033[94m"                     # Puente triste
PURPLE = "\033[35m"                   # Vuelve
CYAN = "\033[96m"                     # Versos
WHITE = "\033[97m"                    # Intro

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def escribir(texto, velocidad=0.06, pausa_final=0.5, color=WHITE, estilo=""):
    sys.stdout.write(estilo + color)
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidad)
    sys.stdout.write(RESET + "\n")
    time.sleep(pausa_final)

def banner():
    print(f"{YELLOW}╔══════════════════════════════════╗{RESET}")
    print(f"{YELLOW}║ {BOLD}♪ NOW PLAYING: {WHITE}YO SOY TU MAESTRO {YELLOW}║{RESET}")
    print(f"{YELLOW}╚══════════════════════════════════╝{RESET}\n")

def chorus():
    """Función para el coro repetitivo"""
    # Parte A
    escribir("Yo soy tu maestro quien supo enseñarte", velocidad=0.05, pausa_final=0.2, color=YELLOW)
    escribir("Fui el segundo en tu vida pero el primero en amarte", velocidad=0.05, pausa_final=0.8, color=YELLOW)
    escribir("Cómo es posible que me digas que lo amas", velocidad=0.06, pausa_final=0.2, color=YELLOW)
    escribir("Cuando yo sé que soy el dueño de tu cama", velocidad=0.06, pausa_final=1.2, color=YELLOW)
    
    # Parte B
    escribir("Yo soy tu maestro quien supo enseñarte", velocidad=0.05, pausa_final=0.2, color=YELLOW)
    escribir("De tu cuerpo yo conozco hasta la más intima parte", velocidad=0.05, pausa_final=0.8, color=YELLOW)
    escribir("Cómo es posible que me digas que lo amas", velocidad=0.06, pausa_final=0.2, color=YELLOW)
    escribir("Cuando yo sé que soy el dueño de tu cama", velocidad=0.06, pausa_final=2.0, color=YELLOW)

def main():
    limpiar()
    banner()
    # --- INTRO ---
    time.sleep(1) # Pequeña espera inicial
    escribir("Baby I'll be there...", velocidad=0.08, pausa_final=1.5, color=WHITE)
    escribir("Esperando por tu amor", velocidad=0.08, pausa_final=2.5, color=WHITE)

    # --- VERSO 1 ---
    escribir("Dime la verdad...", velocidad=0.07, pausa_final=1.0, color=CYAN)
    escribir("¿Tú ta' segura que tú quieres volver con él?", velocidad=0.05, pausa_final=0.8, color=CYAN)
    escribir(f"Te va volver tu vida una {BOLD}¡Pesadilla!{RESET}", velocidad=0.05, pausa_final=0.5, color=CYAN)
    escribir("Yo no sé...", velocidad=0.08, pausa_final=0.5, color=CYAN)
    escribir("Pero a ti como que se te olvidó con quién tú ta' hablando", velocidad=0.04, pausa_final=1.0, color=CYAN)

    # --- CORO 1 ---
    print("")
    chorus()

    # --- VERSO 2 ---
    escribir("Cuando estabas afligida en mi tú encontraste amor", velocidad=0.05, pausa_final=0.8, color=CYAN)
    escribir("Y aquella capa de loss que repelló tu corazón", velocidad=0.05, pausa_final=0.8, color=CYAN)
    escribir("Junto a mi tus días grises volvieron a ver el sol", velocidad=0.05, pausa_final=0.8, color=CYAN)
    escribir("Y ahora tú me dices que has vuelto a tu antiguo amor", velocidad=0.05, pausa_final=1.0, color=CYAN)
    
    escribir("Y que lo quieres, lo amas y con él vas a casarte", velocidad=0.04, pausa_final=0.5, color=CYAN)
    escribir("Tratas de hacerme sufrir para que un día llegue a odiarte", velocidad=0.04, pausa_final=0.5, color=CYAN)
    escribir(f"Pero mientras más lo intentas {BOLD}mi amor se hace más grande{RESET}", velocidad=0.05, pausa_final=1.5, color=CYAN)

    # --- CORO 2 ---
    print("")
    chorus()

    # --- PUENTE / BREAK ---
    print("")
    escribir('Roockie me dice "cool hermano te debes resignar"', velocidad=0.05, pausa_final=0.8, color=BLUE)
    escribir("Y ese es el tipo de consejo que no quiero escuchar", velocidad=0.05, pausa_final=0.8, color=BLUE)
    escribir("No puedo seguir viviendo si a mi lado tú no estás...", velocidad=0.06, pausa_final=2.0, color=BLUE)

    # VUELVE SECTION
    escribir("Vuelve...", velocidad=0.12, pausa_final=0.2, color=PURPLE, estilo=BOLD)
    escribir("Te necesito mujer, oh gyal", velocidad=0.06, pausa_final=0.5, color=PURPLE)
    
    escribir("Vuelve...", velocidad=0.12, pausa_final=0.2, color=PURPLE, estilo=BOLD)
    escribir("Mi cuerpo extraña tu calor", velocidad=0.06, pausa_final=1.5, color=PURPLE)

    escribir("Vuelve...", velocidad=0.12, pausa_final=0.2, color=PURPLE, estilo=BOLD)
    escribir("Te necesito mujer, oh gyal", velocidad=0.06, pausa_final=0.5, color=PURPLE)
    
    escribir("Vuelve...", velocidad=0.12, pausa_final=0.2, color=PURPLE, estilo=BOLD)
    escribir("Que estoy ardiendo de pasión...", velocidad=0.06, pausa_final=2.0, color=PURPLE)

    # --- CORO 3 ---
    print("")
    chorus()

    # --- VERSO 3 (Recuerdos) ---
    escribir("Y yo recuerdo aquellos besos como si hubiese sido ayer", velocidad=0.05, pausa_final=0.8, color=CYAN)
    escribir("Lo dulce de tus labios que para mi sabían a miel", velocidad=0.05, pausa_final=0.8, color=CYAN)
    escribir("Mi cuerpo poco a poco adentrándose en tu ser", velocidad=0.06, pausa_final=1.0, color=CYAN)
    
    escribir(f"{ITALIC}Oh gosh, y lo tierno de tu piel...{RESET}", velocidad=0.07, pausa_final=1.2, color=CYAN)
    
    escribir("Susurros en tus oídos que te hacían excitar", velocidad=0.05, pausa_final=0.8, color=CYAN)
    escribir("Lo bien que nos sentíamos a la hora de amar", velocidad=0.05, pausa_final=0.8, color=CYAN)
    escribir("Cada minuto, cada segundo, lo solíamos disfrutar, baby", velocidad=0.04, pausa_final=1.5, color=CYAN)
    
    escribir(f"{DIM}Pero ahora ya no estás...{RESET}", velocidad=0.09, pausa_final=2.0, color=DIM)

    # --- CORO FINAL / OUTRO ---
    print("")
    escribir("Yo soy tu maestro quien supo enseñarte...", velocidad=0.06, pausa_final=0.5, color=YELLOW)
    escribir("Fui el segundo en tu vida pero el primero en amarte...", velocidad=0.06, pausa_final=1.0, color=YELLOW)
    escribir("Cómo es posible que me digas que lo amas...", velocidad=0.07, pausa_final=0.5, color=YELLOW)
    escribir("Cuando yo sé que soy el dueño de tu cama...", velocidad=0.08, pausa_final=2.0, color=YELLOW)

    print(f"\n{DIM}----  FIN  ----{RESET}")

if __name__ == "__main__":
    main()
