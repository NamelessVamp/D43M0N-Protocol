import sys
import time
import shutil  # Librería para medir la consola
from colorama import init, Fore, Style

# --- INICIALIZACIÓN ---
init(autoreset=True)

# --- PALETA DE COLORES ---
ROJO = Fore.RED + Style.BRIGHT
BLANCO = Fore.WHITE + Style.DIM
RESET = Style.RESET_ALL

# ==========================================
# BASE DE DATOS DE ARTE (TUS 3 FRAGMENTOS)
# ==========================================

ARTE_GRANDE = r"""
             ...*%%%#:- %%%%%#=.     ...#%#-.     ..==*++-.  .-#%%%#....+#%%%%%%%%%+:..                
              ...+%%+=:.-#%%#+-.     .=%%%=.     ...%%#%%-. .#%%%#:....-*%%%=:-*#%%+.  .............
                ..*%=.  .#%%:.      ..+%%%#.       .+#=#%-. -%*%%-.     =%%%=. ..+%+.  .............
                 .=%#.. .#%*.       .-%%%%%+.       =%-=%+..=#:*%=.    .-%%%:....:*:................
                 ..*%=..=%%-.       .=%%-+%#........=#::%*:.#%-+%=......-%%#:...+%=.................
...               .-%%++%%#:.     ..:#%*:+%%+:......:#:.*#-=%*:+%=.......%%%%%%%#+..................
........           .#%#%%%-.........+%%%%%%%%+......-%=.:%*#%=.+%=...   :%%%:::...       ......--...
....................=%%%%#:........:%%%%%%%%%*..    =%=..*%%#..+%=.     :%%=.           .....=%@@@=.
....................:%%%%*........:#%%+..:*%%#-..  .=#:..+%%+..+%+..  ..:%#+.         .....+@@@@@@=.
.....................=%%%=..   .+#%%%%%%*#%%%%%#=..-%%%*:=%%#+#%%%*:.-=*#%%%*+=.........=#@@@@@@@*..
..........          ..-=-:.    .:=++++=:.:+*#*#*=.:--==--.==.=+====:.=++====+=:......=#@@@@@@@@@@#:.
..=:....                                                                   ......:+@@@@@@@@%*@@@@=..
.=@@*:......                                                       ..........:=#@@@@@@@@%=..%@@@*...
..=@@%+.....                                                       ......-+#@@@@@@@@@@@@%:.+@@@@:...
..=@@@@@#=..........                                       .........:=#@@@@@@@@@@#=:.=@@@*:%@@@+....
...%@@%%@@@@%=:.......................    ......................:+%@@@@@@@@@@#-......:%@@%*@@@%:....
...=@@@-.=#@@@@@@%*=-::................................::-=*#%@@@@@@@@@@#+:...........+@@@@@@@*.....
....#@@#..:%@@@@@@@@@@@@@@%%%##***+++++++++***###%%@@@@@@@@@@@@@@@@#+-.........     ...#@@@@@#:..   
....=@@@-:#@@@#:..:-+#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@%*=-:.........          ...:@@@@@=...   
.....%@@%+@@@#:.............::-==++***#####****+++=--::..............                 ..=@@@%:...   
.....=@@@@@@@-...      .........................................                      ....::....    
   ...#@@@@@+...                                                                        ......      
   ...-%@@@%....                                                                                    
   ....-%@@+..                                                                                      
     ....:....                                                                                      
      ........
"""

ARTE_CHICO = r"""
	......*%#-=%%%*.   .=%=.   .=*+=. .*%%*.+%%%%%%=.           
          .-%:..#%=..   .#%#.    .%+%: =#%+.  .#%=..=%= .........
           .#+..#%.     +%%%=     #:#+.*-#+....#%=...*...........
..          :%++%#.    .*#:%#.....#.+#:%-*+....*%%##%-...........
.....       .#%%%......=%%%%%*....#=.%##.*+    #%-.      ....-*-.
.............=%%#.....:%%:.*%#.  .#:.*%=.** ##:      ...-@@@@.
............ .#%=   .%%%%#*%%%%%.*%%*=%*%%%#:%%%%%%-....-%@@@@@+.
.-:..                 ... ......       ..        ....=@@@@@%@@@-.
.+@*....                                   .....:+%@@@@@@%.=@@*..
.:@@@@-......                        .......:#@@@@@@%-.-@@:%@@.. 
..#@*-%@@@#+:.........................-+#@@@@@@%+:......%@@@@*...
..:@@..@@@#%@@@@@@@@@@%%%%%%@@@@@@@@@@@@@@%*:......   ..:@@@@..  
...#@%%@@:......::-=+*##%%%%%##**+=-:.........         ..=@@=..  
...:@@@@=..    ....................... ..               .......  
  ..=@@%...                                                      
  ...-*:.                                                        
    ..... 
"""

ARTE_MEDIANO = r"""
            - ###* *####=      *##      .*##*.   *###= +*#######*:              
              -#    *#:        ###        #:#-   #+#      *##    #+             
               *=   *#        +###=       *.:*  .- #      *##     :             
                #  .#*        ## *#       *  #  ** #      *#*   =#              
                ##-##        -## *##      *  =-.#  #      =##**+.               
                :###+        #######.     *- .##*  #      *#-              .@%  
                 ###:       *#*   ##+     #   ##.  #      *#             .@@@@* 
                 =##      *#####+#####+  -##+ ##++###=  =*###+=        *@@@@@%  
                                                                    *@@@@@@@@@  
 =%                                                             -%@@@@@#  @@@   
  +@*                                                       =%@@@@@@@@@  =@@%   
  =@@@@:                                                #@@@@@@@#    @@+ @@@    
   @@::@@@@*                                       *@@@@@@@@=        @@@#@@#    
   *@@   *@@@@@@@#*=:                    -=*#%@@@@@@@@@*              @@@@@     
    @@. =@@#   .=#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#=.                   =@@@+     
    *@@.@@%                                                            +@%      
     @@@@@                                                                      
     -@@@=                                                                      
      +@@      
"""

# ==========================================
# LÓGICA DEL SISTEMA (INTELIGENCIA RESPONSIVA)
# ==========================================

def medir_ancho_arte(arte_str):
    """Calcula la línea más larga de un arte ASCII."""
    lineas = arte_str.split('\n')
    ancho_max = 0
    for linea in lineas:
        if len(linea) > ancho_max:
            ancho_max = len(linea)
    return ancho_max

def seleccionar_arte_responsivo():
    """Selecciona el arte basado en el tamaño de la ventana."""
    
    # 1. Obtener el ancho actual de la terminal (columnas)
    ancho_terminal = shutil.get_terminal_size().columns
    
    # 2. Medir nuestros assets
    ancho_grande = medir_ancho_arte(ARTE_GRANDE)
    ancho_mediano = medir_ancho_arte(ARTE_MEDIANO)
    
    # 3. Lógica de selección (Prioridad: Grande -> Mediano -> Chico)
    if ancho_terminal >= ancho_grande:
        return ARTE_GRANDE, "FULL_RES"
    elif ancho_terminal >= ancho_mediano:
        return ARTE_MEDIANO, "MID_RES"
    else:
        return ARTE_CHICO, "LOW_RES"

def type_writer(texto, velocidad=0.005):
    print(ROJO, end="")
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidad)
    print(RESET)

def iniciar_consola():
    print("\n")
    
    # --- FASE 1: DETECCIÓN DEL ENTORNO ---
    arte_seleccionado, modo_display = seleccionar_arte_responsivo()
    ancho_actual = shutil.get_terminal_size().columns
    
    # --- FASE 2: HEADER ---
    print(ROJO + "="*ancho_actual) # La línea se adapta al ancho total
    type_writer(f"[+] DETECTED RESOLUTION: {ancho_actual} COLS", 0.005)
    type_writer(f"[+] DISPLAY MODE: {modo_display}", 0.005)
    time.sleep(0.2)
    
    # --- FASE 3: RENDERIZADO ---
    print(ROJO)
    for linea in arte_seleccionado.split('\n'):
        if linea.strip(): 
            print(linea)
            # Velocidad adaptativa: Si es grande, imprime más rápido
            velocidad = 0.002 if modo_display == "FULL_RES" else 0.01
            time.sleep(velocidad) 
            
    # --- FASE 4: FOOTER ---
    print(BLANCO + "-"*ancho_actual)
    print(f"{ROJO} >> AWAITING INPUT...{RESET}\n")

# --- MAIN ---
def main():
    iniciar_consola()

if __name__ == "__main__":
    main()