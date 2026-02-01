#----Rólate otro pa' tronar: Sandro Malandro----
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

# Paleta "4:20 Aesthetic"
YELLOW = "\033[38;2;245;245;36m"     # Amarillo Ácido (Chorus)
GREEN = "\033[38;2;57;255;20m"       # Verde Neón (Rap intenso)
CYAN = "\033[96m"                    # Versos Chill
WHITE = "\033[97m"                   # Narrativa sentimental
GRAY = "\033[90m"                    # Ad-libs

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def escribir(texto, velocidad=0.06, pausa_final=0.4, color=WHITE, estilo=""):
    sys.stdout.write(estilo + color)
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        # Pequeña variación para simular el flow humano
        time.sleep(velocidad)
    sys.stdout.write(RESET + "\n")
    time.sleep(pausa_final)

def banner():
    print(f"{GREEN}╔═══════════════════════════════════════╗{RESET}")
    print(f"{GREEN}║ {BOLD}♪ NOW PLAYING: {YELLOW}Rólate otro pa' tronar {GREEN}║{RESET}")
    print(f"{GREEN}╚═══════════════════════════════════════╝{RESET}\n")

def estribillo():
    """Función para el coro repetitivo"""
    escribir("Así es, ¿y qué le hace uno? (Ah—ah)", velocidad=0.05, pausa_final=0.5, color=YELLOW)
    escribir("Con el humo los esfumo (ah—ah)", velocidad=0.05, pausa_final=0.5, color=YELLOW)
    escribir("Los problemas me los fumo (ah—ah)", velocidad=0.05, pausa_final=0.5, color=YELLOW)
    escribir(f"Así es y así será, {BOLD}rólate otro pa tronar{RESET}", velocidad=0.04, pausa_final=1.0, color=YELLOW)

def main():
    limpiar()
    banner()
    


    # --- INTRO ---
    time.sleep(0.5)
    escribir("Yeah, ay...", velocidad=0.1, pausa_final=0.5, color=GRAY)
    escribir("Yah—yah...", velocidad=0.1, pausa_final=0.5, color=GRAY)
    escribir("Mm...", velocidad=0.1, pausa_final=1.0, color=GRAY)

    # --- VERSO 1 (Chill Flow) ---
    escribir("Me gusta prender la brasa", velocidad=0.07, pausa_final=0.5, color=CYAN)
    escribir("Así la luna me abraza", velocidad=0.07, pausa_final=0.5, color=CYAN)
    escribir("Con cheve todo se pasa", velocidad=0.07, pausa_final=0.5, color=CYAN)
    escribir("O al menos dice la raza", velocidad=0.07, pausa_final=1.0, color=CYAN)
    
    escribir("Hoy... Quiero andar de fiesta", velocidad=0.08, pausa_final=0.5, color=CYAN)
    escribir("Simón... Aquí la banda 'tá bien puesta", velocidad=0.05, pausa_final=1.5, color=CYAN)

    # --- VERSO SENTIMENTAL (Flow más rápido y seguido) ---
    escribir("Hoy quiero olvidarme de todas las veces cuando yo te hacía mi mujer", velocidad=0.04, pausa_final=0.2, color=WHITE)
    escribir("Quiero fumar y beber hasta el amanecer sin saber qué va a ser", velocidad=0.04, pausa_final=0.2, color=WHITE)
    escribir("Porque, al parecer, no quisiste ser", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Pa mí esa mujer, que me haga entender", velocidad=0.05, pausa_final=0.5, color=WHITE)

    escribir("¿Cómo le digo que ya no es lo mismo", velocidad=0.05, pausa_final=0.1, color=WHITE)
    escribir("Y que muero de miedo al saber que no te voy a ver?", velocidad=0.04, pausa_final=0.8, color=WHITE)

    escribir("Me da miedo perder, ya me empezó a doler", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Las caricias y todo el olor de tu piel", velocidad=0.05, pausa_final=0.5, color=WHITE)
    escribir("Cerré las cicatrices, de alcohol me bañé", velocidad=0.05, pausa_final=0.2, color=WHITE)
    escribir("Tanto que me ha golpeado la vida...", velocidad=0.06, pausa_final=0.2, color=WHITE)
    escribir(f"{BOLD}Y le sigo de pie, un día a la vez{RESET}", velocidad=0.06, pausa_final=1.2, color=WHITE)

    # --- PUENTE RAP ---
    escribir("Loco de nuez", velocidad=0.06, pausa_final=0.5, color=GREEN)
    escribir("Yo ya me olvidé de tu boca y también bloquee", velocidad=0.04, pausa_final=0.5, color=GREEN)
    escribir("Todas esas caricias rotas, ¿cómo la ves?", velocidad=0.04, pausa_final=0.5, color=GREEN)
    escribir("A mí también me sobran otras, pos cada quien", velocidad=0.04, pausa_final=0.5, color=GREEN)
    escribir("Hoy me la curo con la mota, mi Mary Jane", velocidad=0.05, pausa_final=1.5, color=GREEN)

    # --- AD-LIBS ---
    print("") 
    escribir("Yeah, ay... Yah—yah... Mm", velocidad=0.08, pausa_final=1.5, color=GRAY)

    # --- CORO 1 ---
    print("")
    estribillo()
    time.sleep(0.5) # Pausa entre repeticiones
    estribillo()
    
    # --- VERSO 3 (RAP DURO - VELOCIDAD ALTA) ---
    print("")
    escribir("Rólate otro pinche toquesón y fondo, no respondo", velocidad=0.035, pausa_final=0.2, color=GREEN)
    escribir("Siempre encontraste lo hondo, lo cachondo", velocidad=0.035, pausa_final=0.2, color=GREEN)
    escribir("Si me tira, le respondo y se lo pongo", velocidad=0.035, pausa_final=0.2, color=GREEN)
    escribir("Se me pone de pechito y la deschongo como hongo", velocidad=0.035, pausa_final=1.0, color=GREEN)

    # Bloque repetitivo (Flow constante)
    for i in range(2):
        color_verso = CYAN if i == 0 else GREEN
        escribir("Siempre loco, nunca triste", velocidad=0.05, pausa_final=0.2, color=color_verso)
        escribir("Si otro güey la desviste", velocidad=0.05, pausa_final=0.2, color=color_verso)
        escribir("No hay pedo, así es la vida", velocidad=0.05, pausa_final=0.2, color=color_verso)
        escribir("No se agüite, usted despique", velocidad=0.05, pausa_final=0.2, color=color_verso)
        escribir("Polvo por el tabique", velocidad=0.05, pausa_final=0.2, color=color_verso)
        escribir("Dedo pa'l que critique", velocidad=0.05, pausa_final=0.2, color=color_verso)
        escribir("Si ando como ando es porque quiero", velocidad=0.04, pausa_final=0.2, color=color_verso)
        escribir("Pa que se me ubique", velocidad=0.05, pausa_final=1.0, color=color_verso)

    # --- CORO FINAL ---
    print("")
    estribillo()
    time.sleep(0.5)
    estribillo()

    print(f"\n{DIM}----  Sandro Malandro  ----{RESET}")

if __name__ == "__main__":
    main()
