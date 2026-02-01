#----BBY Romeo: Rusowsky----
#----Lyrics by rasgon-proteico-----

import time
import sys
import os

# --- Colores y Estilos (Aesthetic Rusowsky) ---
RESET = "\033[0m"
BOLD = "\033[1m"
ITALIC = "\033[3m"
DIM = "\033[2m"

YELLOW= "\033[38;2;245;245;36m"       # Principal
BLUE = "\033[94m"       
PURPLE = "\033[35m"     
CYAN = "\033[96m"      
WHITE = "\033[97m"

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def escribir(texto, velocidad=0.07, pausa_final=0.5, color=WHITE, estilo=""):
  
    sys.stdout.write(estilo + color)
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidad)
    sys.stdout.write(RESET + "\n")
    time.sleep(pausa_final)

def banner():
    print(f"{YELLOW}╔══════════════════════════════════╗{RESET}")
    print(f"{YELLOW}║ {BOLD}♪ NOW PLAYING: {YELLOW}    BBY ROMEO     ║{RESET}")
    print(f"{YELLOW}╚══════════════════════════════════╝{RESET}\n")

def main():
    limpiar()
    banner()

    # --- VERSO 1: RUSOWSKY (0:16) ---
    
    escribir("Ah-ah, es horrible no pensar en ti", velocidad=0.07, pausa_final=2.0, color=YELLOW)
    
    escribir("Tan bonito lo que nunca fuimos", velocidad=0.07, pausa_final=1.7, color=YELLOW)

    escribir("No volver a mirarte me tiñó de gris", velocidad=0.07, pausa_final=0.2, color=YELLOW)
    escribir(f"({ITALIC}My eyes on you{RESET})", velocidad=0.05, pausa_final=0.5, color=DIM)

    escribir("Y una vez más", velocidad=0.08, pausa_final=0.1, color=YELLOW)

    escribir("Tu voz cosas preciosas que he vuelto a olvidar", velocidad=0.06, pausa_final=0.2, color=YELLOW)

    escribir("Tu boca, tu mirada, mi baby, quizá", velocidad=0.06, pausa_final=1.0, color=YELLOW)

    escribir("No seamos para el otro, mi baby, quizá", velocidad=0.06, pausa_final=0.7, color=YELLOW)
    
    escribir(f"{ITALIC}(Sí, se llevó mi corazón){RESET}", velocidad=0.05, pausa_final=1.2, color=DIM)
    
    # --- ESTRIBILLO: RUSOWSKY (0:42) ---
    print("")
    escribir("Ah...", velocidad=0.15, pausa_final=1.2, color=PURPLE, estilo=BOLD)
    
    escribir("Y es que yo no sé lo que tiene", velocidad=0.1, pausa_final=1, color=PURPLE)
    
    escribir("Pero mira cómo me tiene", velocidad=0.1, pausa_final=0.8, color=PURPLE)
    
    escribir("No lo olvido nunca, nunca, nunca", velocidad=0.08, pausa_final=0.1, color=PURPLE)
    escribir(f"{ITALIC}(What's your name?){RESET}", velocidad=0.05, pausa_final=0.3, color=CYAN)

    escribir("AAAAAAAhhhh...", velocidad=0.12, pausa_final=0.6, color=PURPLE, estilo=BOLD)
    
    escribir("¿Esa niña qué es lo que tiene?", velocidad=0.08, pausa_final=1, color=PURPLE)
    
    escribir("Porque mira cómo me tiene", velocidad=0.08, pausa_final=0.7, color=PURPLE)
    
    escribir("No lo olvido nunca, nunca, nunca", velocidad=0.06, pausa_final=2.8, color=PURPLE)
    
    # --- POST-ESTRIBILLO (1:09) ---
    escribir("Y ahora es horrible no pensar en ella", velocidad=0.05, pausa_final=1.8, color=YELLOW)
    
    escribir("Se ha olvidado todo lo que éramos", velocidad=0.05, pausa_final=1.2, color=YELLOW)
    
    escribir("Esperó a que algo mejor viniera", velocidad=0.05, pausa_final=1.2, color=YELLOW)
    
    escribir("Y éramos lo que envidiábamos", velocidad=0.1, pausa_final=1.0, color=YELLOW)
    
    escribir("Y ahora es horrible no pensar en ella", velocidad=0.04, pausa_final=1.0, color=YELLOW)

    escribir("Se ha olvidado todo lo que éramos", velocidad=0.08, pausa_final=1.2, color=YELLOW)

    escribir("Esperó a que algo mejor viniera", velocidad=0.08, pausa_final=2.0, color=YELLOW)
    
    # --- VERSO 2: RALPHIE CHOO (1:33) ---
    print("")
    for i in range(2):
        escribir("Baby, nos besamo' en todas partes", velocidad=0.08, pausa_final=0.6, color=BLUE)
        escribir("Nos besamo' en todas partes", velocidad=0.08, pausa_final=0.6, color=BLUE)
    time.sleep(1)

    escribir("Baby, como tú ninguna, eso es real, yo te deseo", velocidad=0.06, pausa_final=1.0, color=BLUE)
    
    escribir("Cántame al oído, llámame 'Baby Romeo'", velocidad=0.05, pausa_final=1.5, color=BLUE)
    
    escribir("Baby, como tú ninguna, en la disco ella lo mueve", velocidad=0.05, pausa_final=0.6, color=BLUE)
    
    escribir("Mami, pero qué locura", velocidad=0.05, pausa_final=0.8, color=BLUE)
   
    # --- PRE-ESTRIBILLO (1:58) ---
    escribir("Sí, se llevó mi corazón...", velocidad=0.08, pausa_final=0.6, color=YELLOW)

    # --- ESTRIBILLO FINAL (2:00) ---
    print("")
    escribir("Ah...", velocidad=0.15, pausa_final=1.2, color=PURPLE, estilo=BOLD)
    
    escribir("Y es que yo no sé lo que tiene", velocidad=0.1, pausa_final=1, color=PURPLE)
    
    escribir("Pero mira cómo me tiene", velocidad=0.1, pausa_final=0.8, color=PURPLE)
    
    escribir("No lo olvido nunca, nunca, nunca", velocidad=0.08, pausa_final=0.1, color=PURPLE)
    escribir(f"{ITALIC}(What's your name?){RESET}", velocidad=0.05, pausa_final=0.3, color=CYAN)

    escribir("AAAAAAAhhhh...", velocidad=0.12, pausa_final=0.6, color=PURPLE, estilo=BOLD)
    
    escribir("¿Esa niña qué es lo que tiene?", velocidad=0.08, pausa_final=1, color=PURPLE)
    
    escribir("Porque mira cómo me tiene", velocidad=0.08, pausa_final=0.7, color=PURPLE)
    
    escribir("No lo olvido nunca, nunca, nunca", velocidad=0.06, pausa_final=2.8, color=PURPLE)


    # --- POST-ESTRIBILLO(2:26) ---
    escribir("Y ahora es horrible no pensar en ella", velocidad=0.05, pausa_final=1.8, color=YELLOW)
    
    escribir("Se ha olvidado todo lo que éramos", velocidad=0.05, pausa_final=1.2, color=YELLOW)
    
    escribir("Esperó a que algo mejor viniera", velocidad=0.05, pausa_final=1.2, color=YELLOW)
    
    escribir("Y éramos lo que envidiábamos", velocidad=0.1, pausa_final=1.0, color=YELLOW)
    
    escribir("Y ahora es horrible no pensar en ella", velocidad=0.04, pausa_final=1.0, color=YELLOW)

    escribir("Se ha olvidado todo lo que éramos", velocidad=0.08, pausa_final=1.2, color=YELLOW)

    escribir("Esperó a que algo mejor viniera", velocidad=0.08, pausa_final=2.0, color=YELLOW)
  
    # --- OUTRO (2:51) ---
    print("")
    escribir("Ella...", velocidad=0.1, pausa_final=0.1, color=YELLOW)

    escribir(f"{DIM}(Ella){RESET}", velocidad=0.1, pausa_final=0.6, color=DIM)

    escribir("Under the moon's eyes, want you to stay?", velocidad=0.06, pausa_final=1.8, color=CYAN)

    escribir("Ella...", velocidad=0.1, pausa_final=1.5, color=YELLOW)

    escribir("Under the moon's eyes, want you to stay?", velocidad=0.06, pausa_final=1, color=CYAN)

    escribir("Ella...", velocidad=0.15, pausa_final=0.2, color=YELLOW)
    for i in range(2):
      escribir(f"{DIM}(Ella; ella){RESET}", velocidad=0.05, pausa_final=0.8, color=DIM)
    
      escribir("Under the moon's eyes, want you to stay?", velocidad=0.06, pausa_final=1, color=CYAN)

    print(f"\n{DIM}----  FIN  ----{RESET}")

if __name__ == "__main__":
    main()
