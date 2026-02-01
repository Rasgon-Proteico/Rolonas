#----NO ME QUIERO CASAR: Bad Bunny----
#----Lyrics adaptadas al flow Nadie Sabe----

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

# Paleta "Nadie Sabe"
RED = "\033[91m"                    # Fronteo / Agresivo
YELLOW = "\033[38;2;245;245;36m"    # Coro / Energía
BLUE = "\033[94m"                   # Sad / Reflexivo
GREEN = "\033[92m"                  # Dinero / Éxito
CYAN = "\033[96m"                   # Parte melódica (Salsa vibe)
WHITE = "\033[97m"                  # Narrativa

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def escribir(texto, velocidad=0.05, pausa_final=0.3, color=WHITE, estilo=""):
    sys.stdout.write(estilo + color)
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidad)
    sys.stdout.write(RESET + "\n")
    time.sleep(pausa_final)

def banner():
    print(f"{RED}╔═══════════════════════════════════════╗{RESET}")
    print(f"{RED}║ {BOLD}♪ NOW PLAYING: {WHITE}NO ME QUIERO CASAR   {RED}║{RESET}")
    print(f"{RED}╚═══════════════════════════════════════╝{RESET}\n")

def coro_principal():
    """El himno del año nuevo"""
    print("")
    escribir("Vamo' a vivir el hoy", velocidad=0.06, pausa_final=0.2, color=YELLOW, estilo=BOLD)
    escribir("Porque mañana yo no sé qué va a pasar", velocidad=0.05, pausa_final=0.2, color=YELLOW)
    
    escribir("Me siento triste, pero se me va a pasar, je", velocidad=0.05, pausa_final=0.5, color=BLUE)
    
    escribir("Mi vida está cabrona, hey", velocidad=0.05, pausa_final=0.2, color=YELLOW)
    escribir(f"Yo no me quiero casar", velocidad=0.06, pausa_final=0.2, color=RED, estilo=BOLD)
    
    escribir(f"{ITALIC}La-la-la, la-la, la-la{RESET}", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Yo no me quiero casar, hey", velocidad=0.05, pausa_final=0.8, color=RED)

def main():
    limpiar()
    banner()
    


    # --- INTRO SAMPLE (Rápido) ---
    escribir("Y si tu man te quiere parar, dile que no", velocidad=0.05, pausa_final=0.1, color=CYAN)
    escribir("Modélale y corre a la disco, yeah", velocidad=0.05, pausa_final=0.1, color=CYAN)
    escribir("Porque tu man, ah, porque tu man, ah", velocidad=0.04, pausa_final=0.1, color=CYAN)
    escribir("Porque tu, porque tu, porque tu", velocidad=0.03, pausa_final=0.5, color=CYAN)
    escribir(f"{BOLD}HEY{RESET}", velocidad=0.02, pausa_final=0.5, color=RED)

    # --- VERSO 1 (Flow Rápido) ---
    escribir("Que levante la mano to el que está haciendo dinero", velocidad=0.04, pausa_final=0.1, color=GREEN)
    escribir("Que venga el Año Nuevo y yo voy a josearlo entero", velocidad=0.04, pausa_final=0.1, color=GREEN)
    escribir("Un día de estos llega mi amor verdadero", velocidad=0.04, pausa_final=0.1, color=WHITE)
    escribir("Pero, quiero hacerme rico primero", velocidad=0.05, pausa_final=0.3, color=GREEN)

    escribir("2026 y yo sigo soltero", velocidad=0.05, pausa_final=0.1, color=RED)
    escribir("W, ando con to mis vaquero'", velocidad=0.04, pausa_final=0.1, color=RED)
    escribir("Me monté en la Cybertruck y me acordé de la Montero", velocidad=0.04, pausa_final=0.1, color=RED)
    escribir(f"De los viejos tiempo'...", velocidad=0.06, pausa_final=0.5, color=DIM)

    escribir("Ya mismo me hago bi sin dejar de ser hetero", velocidad=0.04, pausa_final=0.1, color=WHITE)
    escribir("Ya mismo vo'a tener un hijo, un heredero", velocidad=0.04, pausa_final=0.1, color=WHITE)
    escribir("Vo'a extrañar la calle, la disco y el putero", velocidad=0.04, pausa_final=0.1, color=WHITE)
    
    # Línea larga rápida
    escribir("Pero yo voy a seguir hasta que me caiga 'el caballo y se me pierda el sombrero, je", velocidad=0.035, pausa_final=0.5, color=RED)

    # --- PRE-CORO ---
    escribir("Este año será mejor que el anterior, yo lo sé", velocidad=0.05, pausa_final=0.2, color=YELLOW)
    escribir("Que tú te ve' mejor en ropa interior, yo lo sé, yo lo sé, hey", velocidad=0.04, pausa_final=0.2, color=YELLOW)
    escribir("Yo seré tu amante bandido, Miguel Bosé", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Pero hasta ahí, uoh, hasta ahí, mami, hasta ahí", velocidad=0.04, pausa_final=0.5, color=WHITE)

    # --- CORO 1 ---
    coro_principal()
    escribir("Por ahora celibato, voy a gozar un rato", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Yo no me quiero casar", velocidad=0.05, pausa_final=0.8, color=RED)

    # --- VERSO 2 (Narrativa rápida) ---
    print("")
    escribir("2016, arrebatao con las Cazal", velocidad=0.05, pausa_final=0.1, color=GREEN)
    escribir("Mi casa algún día seis millone' va a tasar", velocidad=0.05, pausa_final=0.1, color=GREEN)
    escribir("Al corillo entero lo voy a engrasar", velocidad=0.05, pausa_final=0.1, color=GREEN)
    escribir("La vida es bonita, la voy a abrazar", velocidad=0.05, pausa_final=0.5, color=YELLOW)
    
    escribir("Trabajando con cojone', aquí nada fue al azar", velocidad=0.04, pausa_final=0.1, color=RED)
    escribir("Malas vibras pa'l carajo, a mí nadie me va a atrasar, hey", velocidad=0.04, pausa_final=0.5, color=RED)

    escribir("Sorry por bostezar, hey", velocidad=0.06, pausa_final=0.1, color=WHITE)
    escribir("Pero es que me aburro fácil", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Si me gusta, yo lo quiero", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Me pongo pa eso y lo tengo fácil", velocidad=0.05, pausa_final=0.5, color=WHITE)

    # La anécdota
    escribir("Una vez me iba a casar...", velocidad=0.06, pausa_final=0.5, color=BLUE)
    escribir("Gracias a Dios que no, guau, diablo, pero casi, hey", velocidad=0.04, pausa_final=0.8, color=RED)

    escribir("Viendo la ciudad de Nueva York montao en taxi", velocidad=0.06, pausa_final=0.5, color=CYAN)
    escribir("Me puse a soñar...", velocidad=0.08, pausa_final=0.5, color=CYAN)
    escribir('Y dije: "mi futuro tengo que cambiarlo hoy"', velocidad=0.05, pausa_final=0.8, color=YELLOW)

    # --- CORO 2 ---
    coro_principal()

    # --- BEAT SWITCH / SALSA SECTION (Lento y Melódico) ---
    print("\n" + f"{DIM}--- Beat Switch ---{RESET}" + "\n")
    time.sleep(1) # Pausa dramática musical
    
    escribir("Y si yo volviera a nacer...", velocidad=0.09, pausa_final=0.5, color=CYAN)
    escribir("Así quisiera ser...", velocidad=0.09, pausa_final=1.0, color=CYAN)
    
    escribir("Para todas las babies, las ladies", velocidad=0.07, pausa_final=0.5, color=CYAN)
    escribir("Me gusta el vino tinto, los atardeceres", velocidad=0.07, pausa_final=0.5, color=CYAN)
    escribir("La risa de mis amigos, la mirada de las mujere'", velocidad=0.07, pausa_final=0.5, color=CYAN)
    escribir("Que tú quiere' estar conmigo, tú no sabes lo que quiere'", velocidad=0.07, pausa_final=0.5, color=CYAN)
    
    escribir(f"Baby, yo soy un peligro... {BOLD}HEY{RESET}", velocidad=0.08, pausa_final=1.0, color=RED)

    # --- OUTRO FRONTEO ---
    escribir("Yo por nadie vo'a cambiar, hey", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Siempre vo'a campear, mami", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Me voy a trampear", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Hoy voy pa la calle, je, acabo de recortar", velocidad=0.04, pausa_final=0.5, color=WHITE)
    
    # La barra pesada
    escribir(f"{BOLD}Yo soy Bad Bunny, no 'fulano de tal'{RESET}", velocidad=0.05, pausa_final=0.8, color=RED)
    
    escribir("Gracia' a la vida pudimo' conectar", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Tú me gustas, no vaya' a malinterpretar", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Pero estoy enfocao, puesto pa apretar", velocidad=0.05, pausa_final=0.1, color=RED)
    escribir("Por el momento contigo no puedo estar, je", velocidad=0.05, pausa_final=0.5, color=WHITE)
    
    escribir("Yo siempre he sido un hijo'e puta, desde Head Start, je", velocidad=0.045, pausa_final=1.0, color=RED)
    
    escribir(f"{ITALIC}Cierra la puerta cuando salga' y pon el no molestar...{RESET}", velocidad=0.06, pausa_final=2.0, color=DIM)

    print(f"\n{DIM}----  NADIE SABE LO QUE VA A PASAR MAÑANA  ----{RESET}")

if __name__ == "__main__":
    main()
