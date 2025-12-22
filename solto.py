import time
import os
import sys
from colorama import init, Fore, Style

init(autoreset=True)

versos = [
    ("Te vi curtindo minhas fita no Insta",                0.043, 0.5),
    ("No mesmo instante, desejei você na minha estante",   0.040, 0.3),
    ("Não em stand by, nós num stand hype",                0.030, 0.1),
    ("Numa convenção de tattoo",                           0.070, 0.5),
    ("Não faltou tato, eu provei seu paladar",             0.060, 0.6),
    ("Você, umas pala dá, quando bebe",                    0.070, 0.2),
    ("Eu, umas merda fiz pelo ego, deby",                  0.070, 0.2),
    ("Chegamos ao fim, feito Derby",                       0.070, 0.2),
    ("Que a tia fuma sem pensar no pulmão",                0.070, 0.5),
    ("Um Show de Truman, vivemos juntos",                  0.070, 0.3),
    ("Um milhão de traumas criamos juntos",                0.070, 0.3),
    ("Um lindo F- fizemos juntos",                         0.070, 0.3),
    ("é... essa porra até valeu a pena.",                  0.090, 2.5),
]

HIGHLIGHT = {
    "Te": Style.BRIGHT,
    "vi": Style.BRIGHT,
    "Insta": Fore.MAGENTA + Style.BRIGHT,
    "estante": Fore.CYAN + Style.BRIGHT,
    "hype": Fore.YELLOW + Style.BRIGHT,
    "tattoo": Fore.GREEN + Style.BRIGHT,
    "paladar": Fore.BLUE + Style.BRIGHT,
    "bebe": Fore.MAGENTA + Style.BRIGHT,
    "Derby": Fore.RED + Style.BRIGHT,
    "Truman": Fore.CYAN + Style.BRIGHT,
    "traumas": Fore.RED + Style.BRIGHT,
    "F-": Fore.MAGENTA + Style.BRIGHT,
    "pena.": Fore.GREEN + Style.BRIGHT,
}

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def typewriter_color(text, delay=0.05):
    palavras = text.split(" ")
    for idx, palavra in enumerate(palavras):
        if idx > 0:
            sys.stdout.write(" ")

        chave = palavra.strip(",.!?\"'")  # remove pontuação básica
        estilo = HIGHLIGHT.get(chave, "")

        for ch in palavra:
            if estilo:
                sys.stdout.write(estilo + ch + Style.RESET_ALL)
            else:
                sys.stdout.write(ch)
            sys.stdout.flush()
            time.sleep(delay)
    print()

def recital():
    clear_screen()
    print((Style.BRIGHT + "🎤 SOLTO - (Djonga ft. Hot) 🎤" + Style.RESET_ALL).center(80))
    time.sleep(2)
    print()

    for linha, char_delay, pausa in versos:
        typewriter_color(linha, delay=char_delay)
        time.sleep(pausa)

    print()
    print((Style.BRIGHT + "Levix" + Style.RESET_ALL).center(80))
    time.sleep(3)

if __name__ == "__main__":
    recital()
