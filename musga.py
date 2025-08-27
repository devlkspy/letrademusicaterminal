import sys
from rich import print
from time import sleep
import colorsys

def gradientedacor(i, total):
    hue = i / total  
    r, g, b = colorsys.hsv_to_rgb(hue, 1, 1)
    return f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"

def letradamusga():
    linhas = [
        ("You keep me under your spell", 0.04),
        ("It's like I waited too long", 0.04),
        ("But all the scars you can see", 0.04),
        ("They're permanent and I'm not", 0.04),
        ("I want an innocent love", 0.04),
        ("The rest of time", 0.06),
        ("But all the scars you can see", 0.05),
        ("When i take my clothes off", 0.05),
        ("Oh, ah-ah, uh-ah, ah-ah, oh", 0.05),
        ("Oh, ah-ah, uh-ah, ah-ah, oh", 0.05),
        ("Oh, ah-ah, uh-ah, ah-ah, oh", 0.05)
    ]

    total_linhas = len(linhas)

    for i, (texto, atraso) in enumerate(linhas):
        cor = gradientedacor(i, total_linhas)  
        for letra in texto:  
            print(f"[{cor}]{letra}[/{cor}]", end="")
            sys.stdout.flush()
            sleep(atraso)
        print()
        sleep(0.5)

letradamusga()
