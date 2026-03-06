from optparse import Option
from re import I

import pygame
import os 
import time

pygame.mixer.init()

mis_canciones = []
print(f"Estoy buscando en: {os.getcwd()}")

for archivo in os.listdir('.'):
    if archivo.endswith(".mp3"):
        mis_canciones.append(archivo)

if not mis_canciones:
    print("no se encontraron canciones en el directorio actual.")
    exit()

print("-- Lista de canciones disponibles --")
for i, cancion in enumerate(mis_canciones):
    print(f"{i + 1}. {cancion}")

seleccion = int(input("selecciona el numero de la cancion para reproducir:"))
indice_seleccionado = seleccion - 1
cancion_seleccionada = mis_canciones[seleccion - 1]


pygame.mixer.music.load(cancion_seleccionada)
pygame.mixer.music.play()
pygame.mixer.music.set_volume(0.5)
print (f"Reproduciendo: {cancion_seleccionada}")

esta_pausado = False

while True:
    if not pygame.mixer.music.get_busy() and not esta_pausado:
        indice_seleccionado += 1
        if indice_seleccionado < len(mis_canciones):
            cancion_seleccionada = mis_canciones[indice_seleccionado]
            pygame.mixer.music.load(cancion_seleccionada)
            pygame.mixer.music.play()
            print(f"Reproduciendo: {cancion_seleccionada}")
        else: 
            print("ya no hay canciones en la lista.")
            break


    print("que quieres hacer? (p)ausar, (r)eproducir, (d)etener o (s)alir o (v)olumen: ")
    accion = input("que quieres hacer?").lower()
    if accion == "p":
        pygame.mixer.music.pause()
        esta_pausado = True
    elif accion == "r":
        pygame.mixer.music.unpause()
        esta_pausado = False
    elif accion == "d":
        pygame.mixer.music.stop()
    elif accion == "v":
        volumen = float(input("ingresa el volumen (0.0 a 1.0): "))
        pygame.mixer.music.set_volume(volumen)
    elif accion == "s":
        print("saliendo del reproductor...")
        pygame.mixer.music.stop()
        break