#----Otro Atardecer: Bad Bunny ft. The Marías----
#----Lyrics adaptadas al vibe----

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

# Paleta "Sunset Vibe"
ORANGE = "\033[38;2;255;145;77m"    # Naranja Atardecer (María)
PURPLE = "\033[35m"                 # Tonos suaves
CYAN = "\033[96m"                   # Bad Bunny (Flow)
WHITE = "\033[97m"                  # Bad Bunny (Verso)
YELLOW = "\033[38;2;245;245;36m"    # Detalles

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
    print(f"{ORANGE}╔══════════════════════════════════════════╗{RESET}")
    print(f"{ORANGE}║ {BOLD}♪ NOW PLAYING: {PURPLE}OTRO ATARDECER {ORANGE}          ║{RESET}")
    print(f"{ORANGE}╚══════════════════════════════════════════╝{RESET}\n")

def coro_maria():
    """El coro soñador de The Marías"""
    escribir("Y no hay que encontrar el atardecer", velocidad=0.07, pausa_final=0.5, color=ORANGE)
    escribir("Hay mucho de mí que te faltó conocer", velocidad=0.06, pausa_final=0.5, color=ORANGE)
    escribir("Si la vida me da de nuevo el placer", velocidad=0.06, pausa_final=0.2, color=ORANGE)
    escribir("Voy a volverte a besar como aquella vez que el sol se escondió", velocidad=0.05, pausa_final=0.8, color=ORANGE)
    
    escribir("Mientras la noche llegaba...", velocidad=0.07, pausa_final=1.0, color=ORANGE)
    escribir(f"No sé qué sucedió, {ITALIC}pero me perdí en tu mirada{RESET}", velocidad=0.06, pausa_final=1.5, color=ORANGE)

def main():
    limpiar()
    banner()
    


    # --- INTRO (María Zardoya) ---
    # Voz muy suave y lenta
    time.sleep(1.0)
    escribir("Aún quedan dos botellas de vino...", velocidad=0.08, pausa_final=0.2, color=ORANGE)
    escribir(f"{DIM}De vino...{RESET}", velocidad=0.08, pausa_final=1.0, color=ORANGE)
    
    escribir("Por si se juntan nuestro' camino'...", velocidad=0.08, pausa_final=0.2, color=ORANGE)
    escribir(f"{DIM}Camino'...{RESET}", velocidad=0.08, pausa_final=1.5, color=ORANGE)

    # --- CORO 1 ---
    print("")
    coro_maria()

    # --- PUENTE INSTRUMENTAL ---
    escribir(f"{DIM}Eh-eh, eh-eh, eh-eh-eh-eh...{RESET}", velocidad=0.1, pausa_final=2.0, color=PURPLE)

    # --- VERSO (Bad Bunny) ---
    # Entra Benito, cambiamos a Blanco/Cyan y un poco más de ritmo
    print("")
    escribir("Oh-oh, mami, dime por qué te fuiste (dime), ey, ey", velocidad=0.05, pausa_final=0.5, color=WHITE)
    escribir("Oh-oh, mami, dime qué tú me hiciste", velocidad=0.05, pausa_final=0.5, color=WHITE)
    
    escribir("Que pasa el tiempo y no te olvido", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Búscame, ya estoy vestido", velocidad=0.05, pausa_final=0.5, color=WHITE)
    
    escribir("Hoy sí o sí, yo me quedo en un cuarto que no es mío", velocidad=0.045, pausa_final=0.2, color=WHITE)
    escribir("Déjame acariciarte hasta quedarno' dormido'", velocidad=0.045, pausa_final=0.5, color=WHITE)
    
    # Línea rápida
    escribir("Yo haciéndote cosas nueva' y tú improvisando gemido'", velocidad=0.04, pausa_final=1.0, color=WHITE)
    
    escribir(f"{DIM}Eh-eh, eh-eh...{RESET}", velocidad=0.08, pausa_final=0.5, color=WHITE)
    
    escribir("Tú a mí me gusta' má' que el dinero, eh-eh-eh", velocidad=0.05, pausa_final=0.5, color=WHITE)
    escribir("Quiero que te vengas tú primero, oh-oh", velocidad=0.05, pausa_final=0.8, color=WHITE)
    
    escribir("A vece' me pregunto qué será de tu vida", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Ojalá un día de estos me escriba'...", velocidad=0.06, pausa_final=1.5, color=WHITE)

    # --- BRIDGE (English Part - The Marías) ---
    # Vuelve la calma y el color naranja/morado
    print("")
    escribir("Babe, you know I'm thinking 'bout you", velocidad=0.07, pausa_final=1.0, color=ORANGE)
    escribir("These days, 'cause I've been thinking 'bout you", velocidad=0.06, pausa_final=1.5, color=ORANGE)

    # --- VERSO 2 (María - Español) ---
    escribir("Vamo' suavecito, me besa' tan bien", velocidad=0.07, pausa_final=0.5, color=PURPLE)
    escribir("Empieza en mi ombligo, termina en mis pies", velocidad=0.07, pausa_final=1.0, color=PURPLE)
    
    escribir("Beni, no te olvido, yo te digo, no te fallaré", velocidad=0.06, pausa_final=0.5, color=PURPLE)
    escribir("No sé qué te hizo, pero yo nunca te dejaré", velocidad=0.06, pausa_final=1.5, color=PURPLE)

    # --- CORO FINAL ---
    print("")
    coro_maria()
    
    # --- OUTRO ---
    time.sleep(0.5)
    escribir(f"{DIM}Mirada...{RESET}", velocidad=0.1, pausa_final=2.0, color=ORANGE)

    print(f"\n{DIM}----  Bad Bunny x The Marías  ----{RESET}")

if __name__ == "__main__":
    main()
