#----YO SIEMPRE CONTESTO: Latin Mafia----
#----Lyrics adaptadas al flow Alt-Pop/R&B----

import time
import sys
import os

def rgb(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

RESET = "\033[0m"
BOLD = "\033[1m"
ITALIC = "\033[3m"
DIM = "\033[2m"

# Paleta "Latin Mafia"
PURPLE = "\033[38;2;150;50;250m"    
PINK = "\033[38;2;255;100;200m"      
BLUE = "\033[94m"                    
CYAN = "\033[96m"                    
WHITE = "\033[97m"                   
RED = "\033[91m"                     

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def escribir(texto, velocidad=0.06, pausa_final=0.3, color=WHITE, estilo=""):
    sys.stdout.write(estilo + color)
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidad)
    sys.stdout.write(RESET + "\n")
    time.sleep(pausa_final)

def banner():
    print(f"{PURPLE}╔═════════════════════════════════════╗{RESET}")
    print(f"{PURPLE}║ {BOLD}♪ NOW PLAYING: {WHITE}YO SIEMPRE CONTESTO  {PURPLE}║{RESET}")
    print(f"{PURPLE}╚═════════════════════════════════════╝{RESET}\n")

def dialogo_principal():
    escribir("Tú", velocidad=0.1, pausa_final=3.5, color=PINK, estilo=BOLD)
    escribir("Nunca hablas de esto", velocidad=0.13, pausa_final=4.5, color=WHITE)
    escribir("Yo", velocidad=0.1, pausa_final=4.5, color=PURPLE, estilo=BOLD)
    escribir("Yo siempre contesto", velocidad=0.1, pausa_final=6, color=PURPLE)


def main():
    limpiar()
    banner()
    
    # --- INTRO (00:08)---
    escribir("Vuélvelo a hacer...", velocidad=0.1, pausa_final=3.3, color=DIM)
    escribir("Todo se hace noche", velocidad=0.1, pausa_final=4.6, color=BLUE)
    escribir("Vuelve a estar acá", velocidad=0.08, pausa_final=1, color=BLUE)
    escribir("Mmm, tú...", velocidad=0.15, pausa_final=3.5, color=PINK)
    
    # --- DIÁLOGO 1 (00:26)---
    dialogo_principal()
    
    # --- INTERLUDIO EMOCIONAL (00:50)---
    escribir("¿Qué pasó?", velocidad=0.06, pausa_final=0.2, color=RED)
    escribir("¿Estás bien?", velocidad=0.06, pausa_final=1.8, color=RED)
    
    escribir("Soñaba...", velocidad=0.15, pausa_final=2, color=CYAN)
    escribir("Soñaba que aliviaba si te duele", velocidad=0.12, pausa_final=4, color=CYAN)
    escribir("¿Por qué tú en mí sí puedes?", velocidad=0.07, pausa_final=3.7, color=PINK)
    
    # --- SECCIÓN: SALVEMOS ESTO (1:11)---
    escribir("Salvemos esto (muah)", velocidad=0.07, pausa_final=0.3, color=PURPLE, estilo=BOLD)
    escribir("(quiero a ser demasiadas cosas)", velocidad=0.05, pausa_final=0.2, color=DIM, estilo=ITALIC)
    escribir("(Sólo que a veces no sé por dónde empezar)", velocidad=0.05, pausa_final=0.8, color=DIM, estilo=ITALIC)

    escribir("Que si se va", velocidad=0.07, pausa_final=3, color=WHITE)
    escribir("UUUh", velocidad=0.07, pausa_final=1, color=WHITE)
    escribir("Lo sabes", velocidad=0.15, pausa_final=3, color=WHITE)
    escribir("Se nos olvida caminar", velocidad=0.09, pausa_final=5.8, color=BLUE)
    
    # --- CORO (1:34)---
    escribir("Si me muero...", velocidad=0.12, pausa_final=4.2, color=CYAN, estilo=ITALIC)
    escribir("Ven a buscarme", velocidad=0.08, pausa_final=3.8, color=CYAN)
    escribir("Tan pronto tengas otro cuerpo", velocidad=0.06, pausa_final=3.2, color=WHITE)
    escribir("Y otra forma de mirarme", velocidad=0.07, pausa_final=5.3, color=PINK)
   
    #--- Repetición con ligera variación en lyrics(1:57)---
    escribir("Si me muero", velocidad=0.1, pausa_final=3.7, color=CYAN)
    escribir("Ven a buscarme", velocidad=0.08, pausa_final=3.8, color=CYAN)
    escribir("Tan pronto encuentres otro cuerpo", velocidad=0.1, pausa_final=2.8, color=WHITE)
    escribir("Y otra forma de mirarme", velocidad=0.1, pausa_final=5.3, color=PINK)

    # --- DIÁLOGO 2 (2:20)---
    print("")
    dialogo_principal()

    
    # --- FINAL (2:42)---
    escribir("Salvemos esto (muah)", velocidad=0.07, pausa_final=4.7, color=PURPLE, estilo=BOLD)
    escribir("Que si se va", velocidad=0.07, pausa_final=5, color=WHITE)
    escribir("Lo sabes", velocidad=0.1, pausa_final=3, color=WHITE)
    escribir("Se nos olvida caminar", velocidad=0.1, pausa_final=5.5, color=WHITE)
    escribir("Voy a huir de aquí", velocidad=0.1, pausa_final=2.3, color=WHITE)

    print(f"\n{DIM}----  LATIN MAFIA: YO SIEMPRE CONTESTO  ----{RESET}")

if __name__ == "__main__":
    main()
