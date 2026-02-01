#----mwah :3: rusowsky----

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

# Paleta Rusowsky
PINK = "\033[38;2;255;150;200m"     # Estribillo / Sentimiento
CYAN = "\033[96m"                   # Intro / Cosa mía
BLUE = "\033[94m"                   # Puente / Melancolía
PURPLE = "\033[35m"                 # Deseos / Imposible
WHITE = rgb(255, 255, 255)          # Versos rítmicos
GLITCH = rgb(150, 150, 150)         # Efectos de repetición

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
    print(f"{PINK}╔═══════════════════════════════════════╗{RESET}")
    print(f"{PINK}║ {BOLD}♪ NOW PLAYING: {WHITE}mwah :3                {PINK}║{RESET}")
    print(f"{PINK}╚═══════════════════════════════════════╝{RESET}\n")

def estribillo_principal():
    """El núcleo de la canción"""
    escribir("Poco a poco pasa el tiempo, corazón roto", velocidad=0.05, pausa_final=3, color=PINK, estilo=BOLD)
    escribir("Todo lo que quiero es hundirme en tu mira-da", velocidad=0.06, pausa_final=0.3, color=PINK)
    escribir("Baby, no te raye'; es cosa mía", velocidad=0.05, pausa_final=0.2, color=CYAN)
    escribir("Aunque quiera, no te digo na-da", velocidad=0.07, pausa_final=0.5, color=CYAN)
    
    escribir("Daría lo que fuera por decirtе-e-e", velocidad=0.08, pausa_final=0.3, color=PURPLE)
    escribir("Que mе dejes en paz", velocidad=0.1, pausa_final=0.4, color=PURPLE, estilo=ITALIC)
    escribir("Si me mira' de esa forma, es imposible-e-e", velocidad=0.07, pausa_final=0.8, color=PURPLE)

def main():
    limpiar()
    banner()
    time.sleep(5)

    # --- INTRO 00:05 ---
    for _ in range(2):
        escribir("(Cosa mía)", velocidad=0.1, pausa_final=2, color=CYAN, estilo=DIM)

    escribir("(Cosa mía)", velocidad=0.1, pausa_final=1.5, color=CYAN, estilo=DIM)
    print("")
    # --- VERSO ---
    escribir("Todo el tiempo conectada" , velocidad=0.05, pausa_final=0.8, color=WHITE)
    escribir("Te quedaste sin mí, sin mí", velocidad=0.1, pausa_final=1, color=WHITE)
    escribir("Todo el tiempo conectada ", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Te quedaste sin mí, sin mí, sin mí ", velocidad=0.05, pausa_final=1, color=WHITE)

    # --- PUENTE ---------------------------------------------------------------------------------------------------------------
    print("")
    escribir("Te quedaste sin mí", velocidad=0.08, pausa_final=0.4, color=BLUE)
    escribir("Porque ya tienes compañía", velocidad=0.07, pausa_final=0.4, color=BLUE)
    escribir("Y aunque no quiera, yo me acuerdo", velocidad=0.07, pausa_final=0.4, color=BLUE)
    escribir("Que tú has deja'o de ser mi niña", velocidad=0.08, pausa_final=1.0, color=BLUE)

    # --- ESTRIBILLO ---
    print("")
    estribillo_principal()

    # --- INTERLUDIO (Glitch Effect) ---
    print("")
    escribir("Po-Po-Po-Po-Po-Poco a poco pasa el tiempo...", velocidad=0.03, pausa_final=0.2, color=GLITCH)
    escribir("corazón roto", velocidad=0.05, pausa_final=0.3, color=PINK)
    escribir("Todo lo que quiero es hundirme en tu mira-da", velocidad=0.06, pausa_final=0.4, color=PINK)
    
    # Repetición rápida del sentimiento
    escribir("Daría lo que fuera por decirte-e-e", velocidad=0.05, pausa_final=0.2, color=PURPLE)
    escribir("Que me dejes en paz", velocidad=0.08, pausa_final=0.3, color=PURPLE)
    escribir("Si me mira' de esa forma, es imposible-e-e", velocidad=0.06, pausa_final=1.0, color=PURPLE)

    # --- OUTRO (Fade out / Loops) ---
    print("")
    for _ in range(3):
        escribir("(Baby, no te raye') Cosa mía", velocidad=0.05, pausa_final=0.1, color=CYAN)
    
    escribir("(Baby, no te raye') Daría lo que fuera por decirte-e-e", velocidad=0.04, pausa_final=0.1, color=PURPLE)
    escribir("(Baby, no te raye') Que me dejes en paz", velocidad=0.04, pausa_final=0.1, color=PURPLE)
    escribir("(Baby, no te raye') Si me mira' de esa forma, es imposible-e-e", velocidad=0.04, pausa_final=0.3, color=PURPLE)

    # El final hablado
    print("")
    escribir("(Baby, no te ra—)", velocidad=0.03, pausa_final=0.5, color=GLITCH)
    escribir("¿Viste?, ¿otra?, ¿viste? ¿Otra ve'?", velocidad=0.1, pausa_final=0.4, color=WHITE, estilo=DIM)
    escribir("¿Viste?, ¿otra?, ¿viste?", velocidad=0.12, pausa_final=1.5, color=WHITE, estilo=DIM)

    print(f"\n{DIM}----  rusowsky : mwah :3  ----{RESET}")

if __name__ == "__main__":
    main()
