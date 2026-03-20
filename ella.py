import turtle
import random
import pygame

# --- Reproducir música ---
#def reproducir_musica():
    #pygame.mixer.init()
    #pygame.mixer.music.load("cancion4.mp3")
    #pygame.mixer.music.play(-1)  # -1 para reproducir en bucle infinito

#reproducir_musica()

# --- Dibujo ---
t = turtle.Turtle()
t.speed(0)
t.pensize(2)
t.hideturtle()

def dibujar_fondo():
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.tracer(0)
    fondo = turtle.Turtle()
    fondo.hideturtle()
    fondo.penup()

    # Césped
    fondo.goto(-400, -400)
    fondo.color("ForestGreen")
    fondo.begin_fill()
    fondo.pendown()
    fondo.forward(800)
    fondo.left(90)
    fondo.forward(200)
    fondo.left(90)
    fondo.forward(800)
    fondo.left(90)
    fondo.forward(200)
    fondo.end_fill()
    fondo.penup()

    # Estrellas
    fondo.color("white")
    for _ in range(150):
        x = random.randint(-400, 400)
        y = random.randint(0, 400)
        fondo.goto(x, y)
        fondo.dot(random.randint(2, 6))  # Diferentes tamaños de estrella

    screen.tracer(1)

dibujar_fondo()

def go(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def hojas(angulo, escala=1):
    t.begin_fill()
    t.seth(angulo)
    t.circle(75.61*escala,121.08)
    t.seth(angulo+175.63)
    t.circle(72.70*escala, 129.82)
    t.end_fill()

def flor(x, y, escala=1, petal_color="Pink", center_color="Gold"):
    t.pencolor(petal_color)
    t.fillcolor(petal_color)
    go(x, y)
    t.begin_fill()
    for angle in [330.2, 42.2, 114.2, 186.2, 258.2]:
        t.seth(angle)
        t.circle(22.66*escala, 236.14)
    t.end_fill()
    t.pencolor(center_color)
    t.fillcolor(center_color)
    go(x-4.81*escala, y+20.88*escala)
    t.begin_fill()
    t.seth(90)
    t.circle(22.5*escala)
    t.end_fill()

def ramo(x, y, escala=1, colores_flores=None):
    if colores_flores is None:
        colores_flores = ["LightPink", "Thistle", "LightBlue", "Plum", "PowderBlue"]

    t.pensize(3)
    t.pencolor("DarkKhaki")
    t.fillcolor("Khaki")
    go(x+40.03*escala, y-167.53*escala)
    t.begin_fill()
    t.seth(104.91)
    t.circle(120.54*escala, 29.94)
    t.seth(49.57)
    t.circle(-315.30*escala, 15.58)
    t.seth(33.99)
    t.circle(172.07*escala, 64.94)
    t.seth(185.9)
    t.circle(227.51*escala, 53.26)
    t.seth(239.17)
    t.circle(99.15*escala, 72.41)
    t.seth(213.64)
    t.circle(74.25*escala, 50.32)
    t.seth(336.29)
    t.circle(108.41*escala, 47.43)
    t.end_fill()

    go(x-37.02*escala, y-69.53*escala)
    t.begin_fill()
    t.seth(98.75)
    t.circle(-121.74*escala, 54.75)
    t.seth(131.6)
    t.circle(187.54*escala, 48.16)
    t.seth(253.4)
    t.circle(134.51*escala, 95.25)
    t.end_fill()

    t.pencolor("MediumVioletRed")
    t.fillcolor("LightPink")
    go(x+69.69*escala, y-55.52*escala)
    t.begin_fill()
    t.seth(184.72)
    t.circle(90.59*escala, 53.66)
    t.seth(127.63)
    t.circle(111.93*escala, 45.5)
    t.seth(234.89)
    t.circle(80.10*escala, 70.23)
    t.seth(9.8)
    t.circle(152.91*escala, 31.68)
    t.seth(311.3)
    t.circle(108.05*escala, 42.6)
    t.seth(58.45)
    t.circle(88.07*escala, 63.09)
    t.end_fill()

    go(x+16.3*escala, y-99.27*escala)
    t.begin_fill()
    t.seth(90)
    t.circle(19.5*escala)
    t.end_fill()

    # Hojas
    t.pencolor("DarkGreen")
    t.fillcolor("LimeGreen")
    go(x-79.30*escala, y+110.03*escala)
    hojas(165.01, escala)
    go(x-122.12*escala, y+151*escala)
    hojas(79.67, escala)

    t.fillcolor("LawnGreen")
    go(x-100.51*escala, y+123.98*escala)
    hojas(119.46, escala)
    go(x-90.46*escala, y+135.14*escala)
    hojas(22.07, escala)

    # Flores
    posiciones = [
        (x+155.36*escala, y+115.58*escala),
        (x+60.97*escala, y+170*escala),
        (x-45.377*escala, y+120*escala),
        (x-11.60*escala, y+41.39*escala),
        (x+65.71*escala, y+85.27*escala)
    ]
    for (px, py), color_flor in zip(posiciones, colores_flores):
        flor(px, py, escala, color_flor, "Gold")

# --- Dibuja los ramos ---
colores_principal = ["LightPink", "Thistle", "LightBlue", "Thistle", "LightPink"]
ramo(0, 0, 1, colores_principal)

colores_ramo1 = ["Plum", "Thistle", "Lavender", "Plum", "Thistle"]  # Morados suaves
colores_ramo2 = ["LightBlue", "PowderBlue", "LightCyan", "LightBlue", "PowderBlue"]  # Azules suaves
colores_ramo3 = ["LavenderBlush", "Pink", "MistyRose", "LightPink", "Pink"]  # Rosados pastel

ramo(-250, -50, 0.5, colores_ramo1)
ramo(200, -70, 0.5, colores_ramo2)
ramo(0, -150, 0.5, colores_ramo3)

# --- Texto de amor ---
t.color("White")
go(0, -330)
t.write("aqui ponen el texto que desen romeos ", align="center", font=("Bradley Hand ITC", 40, "bold"))

turtle.done()
